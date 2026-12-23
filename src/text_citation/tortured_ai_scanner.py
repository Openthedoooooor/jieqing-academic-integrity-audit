"""Tortured Phrases (PPS) & Hard LLM Prompt-Leakage Scanner.

Implements two strictly objective, low-false-positive text integrity checks:
  1. Problematic Paper Screener (PPS) Tortured Phrases Scanner:
     - Loads the full verified PPS dictionary (`pps_tortured_phrases.json`, ~7,942 entries
       compiled from Cabanac, Labbé & Magazinov's PPS under CC BY 4.0) with automatic
       hygiene filtering to eliminate upstream scraper artifacts (where a valid canonical
       term appeared inside the tortured column) and ambiguous common phrases.
     - Bundles a built-in fallback core catalog if the JSON file is absent.
     - Uses Aho-Corasick (`pyahocorasick`) with strict word-boundary enforcement for O(N)
       linear-time scanning (with compiled multi-regex fallback if pyahocorasick is missing).
     - Automatically detects and exempts meta-science / research-integrity papers that
       explicitly discuss tortured phrases or papermills.
  2. Hard LLM Prompt-Leakage Detector (L1):
     - Detects objective leftover LLM assistant utterances embedded inside scientific prose
       (e.g., "Certainly, here is...", "As an AI language model", "Regenerate response",
       "I cannot fulfill this request", "I'm sorry, as an AI", "Here is a revised version",
       "I hope this helps!").
     - Explicitly does NOT include subjective "AI writing style / perplexity" classifiers
       (which suffer high false-positive rates and unfairly penalize ESL authors).
"""

from __future__ import annotations

import argparse
import json
import re
import time
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any, Optional

try:
    import ahocorasick  # type: ignore
except ImportError:  # pragma: no cover
    ahocorasick = None

try:
    from .utils import (
        LEVEL_L1,
        LEVEL_L2,
        extract_text_from_jats,
        extract_text_from_pdf,
        resolve_default_data_dir,
    )
except ImportError:  # pragma: no cover
    from utils import (
        LEVEL_L1,
        LEVEL_L2,
        extract_text_from_jats,
        extract_text_from_pdf,
        resolve_default_data_dir,
    )

# Standard/ambiguous phrases that crept into automated PPS scrapes or occur legitimately in clean prose.
AMBIGUOUS_OR_VALID_BLOCKLIST: frozenset[str] = frozenset(
    {
        "neural network",
        "supervised learning",
        "self-supervised learning",
        "machine learning",
        "mutual information",
        "support vectors",
        "output layer",
        "traffic patterns",
        "cloud computing",
        "cloud platform",
        "character recognition",
        "linear programming",
        "action units",
        "recurrent convolutional",
        "benign cancer",
        "benign tumor",
        "bag of words",
        "document frequency",
        "diabetic retinopathy",
        "activation probability",
        "speech processing",
        "speech signal",
        "smart device",
        "recurrent layer",
        "backbone network",
        "perceived use",
        "technology spillover",
        "higher income levels",
        "small and medium-sized organizations (smes)",
        "surface region",
        "grouping methods",
        "information mining",
        "shared data",
        "eye ailments",
        "oral tract",
        "limit layer",
        "as pursues",
        "with macs",
        "on the off chance",
        "audio sign",
        "sound just",
        "heat move",
        "bunch size",
        "data gain",
        # Valid standard biomedical/scientific terms audited on 3,151 NSFC Jieqing abstracts
        "western blotting",
        "environmental change",
        "data extraction",
        "microbial network",
        "image features",
        "trial results",
        "soil contamination",
        "brain organization",
        "feedback processing",
        "air contamination",
        "water contamination",
        "glucose levels",
        "sleep quality",
        "advanced education",
        "mechanical properties",
        # Valid proteomics/clinical/English phrases audited on 127 full-text Jieqing JATS XMLs
        "search engine",
        "component extraction",
        "exploratory outcomes",
        "outcomes likewise",
    }
)

# High-confidence built-in fallback catalog (canonical PPS tortured phrases) used if JSON file is missing.
BUILTIN_CORE_TORTURED_PHRASES: dict[str, str] = {
    "bosom malignancy": "breast cancer",
    "bosom disease": "breast cancer",
    "bosom cancer": "breast cancer",
    "bosom neoplasm": "breast cancer",
    "counterfeit consciousness": "artificial intelligence",
    "counterfeit neural organization": "artificial neural network",
    "counterfeit neural system": "artificial neural network",
    "counterfeit neural systems": "artificial neural networks",
    "profound learning": "deep learning",
    "profound neural network": "deep neural network",
    "profound neural networks": "deep neural networks",
    "profound neural organization": "deep neural network",
    "flag to commotion": "signal to noise",
    "flag to clamor": "signal to noise",
    "signal to clamor": "signal to noise",
    "arbitrary timberland": "random forest",
    "arbitrary backwoods": "random forest",
    "irregular woodland": "random forest",
    "colossal information": "big data",
    "enormous information": "big data",
    "haze computing": "fog computing",
    "mist registering": "fog computing",
    "cloud registering": "cloud computing",
    "kidney disappointment": "kidney failure",
    "renal disappointment": "renal failure",
    "heart disappointment": "heart failure",
    "cardiovascular breakdown": "heart failure",
    "respiratory disappointment": "respiratory failure",
    "liver disappointment": "liver failure",
    "fluffy rationale": "fuzzy logic",
    "fluffy logic": "fuzzy logic",
    "innate calculation": "genetic algorithm",
    "hereditary calculation": "genetic algorithm",
    "guileless bayes": "naive bayes",
    "gullible bayes": "naive bayes",
    "backing vector machine": "support vector machine",
    "bolster vector machine": "support vector machine",
    "mean squared blunder": "mean squared error",
    "mean square blunder": "mean squared error",
    "root mean square blunder": "root mean square error",
    "flag handling": "signal processing",
    "vitality utilization": "energy consumption",
    "vitality proficiency": "energy efficiency",
    "vitality harvesting": "energy harvesting",
    "worldwide positioning framework": "global positioning system",
    "web of things": "internet of things",
    "net of things": "internet of things",
    "remote sensor organize": "wireless sensor network",
    "remote sensor organization": "wireless sensor network",
    "remote sensor organizations": "wireless sensor networks",
    "remote sensor frameworks": "wireless sensor networks",
    "glucose narrow mindedness": "glucose intolerance",
    "insulin opposition": "insulin resistance",
    "oxidative pressure": "oxidative stress",
    "provocative reaction": "inflammatory response",
    "inciting cytokines": "inflammatory cytokines",
    "cell multiplication": "cell proliferation",
    "cell relocation": "cell migration",
    "cell intrusion": "cell invasion",
    "modified cell death": "programmed cell death",
    "quality articulation": "gene expression",
    "quality metaphysics": "gene ontology",
    "quality philosophy": "gene ontology",
    "quality treatment": "gene therapy",
    "quality transformation": "gene mutation",
    "western smear": "western blot",
    "western smudge": "western blot",
    "western blotting": "western blot",
    "stream cytometry": "flow cytometry",
    "polymerase chain response": "polymerase chain reaction",
    "scanning electron magnifying instrument": "scanning electron microscope",
    "transmission electron magnifying lens": "transmission electron microscope",
    "x-beam diffraction": "x-ray diffraction",
    "fourier change infrared": "fourier transform infrared",
    "nuclear force microscopy": "atomic force microscopy",
    "attractive reverberation imaging": "magnetic resonance imaging",
    "figured tomography": "computed tomography",
    "positron outflow tomography": "positron emission tomography",
    "alzheimer's sickness": "alzheimer's disease",
    "parkinson's sickness": "parkinson's disease",
    "coronary illness": "heart disease",
    "gastric malignancy": "gastric cancer",
    "lung malignancy": "lung cancer",
    "prostate malignancy": "prostate cancer",
    "colorectal malignancy": "colorectal cancer",
    "ovarian malignancy": "ovarian cancer",
    "pancreatic malignancy": "pancreatic cancer",
    "cervical malignancy": "cervical cancer",
    "thyroid malignancy": "thyroid cancer",
    "bladder malignancy": "bladder cancer",
    "hepatic malignancy": "liver cancer",
    "hepatocellular carcinoma": "hepatocellular carcinoma",  # skipped by self-filter
    "malignant growth cells": "cancer cells",
    "malignant growth treatment": "cancer treatment",
    "malignant growth": "cancer",
    "chemotherapy medications": "chemotherapy drugs",
    "hostile to malignancy": "anti-cancer",
    "hostile to tumor": "anti-tumor",
    "hostile to cancer": "anti-cancer",
    "hostile to bacterial": "antibacterial",
    "hostile to oxidant": "antioxidant",
    "hostile to inflammatory": "anti-inflammatory",
    "antimicrobial opposition": "antimicrobial resistance",
    "medication opposition": "drug resistance",
    "medication conveyance": "drug delivery",
    "sedate conveyance": "drug delivery",
    "sedate delivery": "drug delivery",
    "sedate opposition": "drug resistance",
    "nanoparticle union": "nanoparticle synthesis",
    "green union": "green synthesis",
    "warm conductivity": "thermal conductivity",
    "warm stability": "thermal stability",
    "warm steadiness": "thermal stability",
    "warm exchange": "heat transfer",
    "warmth move": "heat transfer",
    "warmth exchange": "heat transfer",
    "sun based vitality": "solar energy",
    "sun based cell": "solar cell",
    "sunlight based vitality": "solar energy",
    "breeze vitality": "wind energy",
    "breeze turbine": "wind turbine",
    "shrewd matrix": "smart grid",
    "keen network": "smart grid",
    "shrewd urban communities": "smart cities",
    "keen urban areas": "smart cities",
    "block chain": "blockchain",
    "square chain": "blockchain",
    "digital assault": "cyber attack",
    "digital security": "cyber security",
    "interruption location": "intrusion detection",
    "interruption identification": "intrusion detection",
    "peculiarity location": "anomaly detection",
    "abnormality location": "anomaly detection",
    "object location": "object detection",
    "face acknowledgment": "face recognition",
    "discourse acknowledgment": "speech recognition",
    "picture division": "image segmentation",
    "picture order": "image classification",
    "picture handling": "image processing",
    "picture reclamation": "image restoration",
    "picture pressure": "image compression",
    "component choice": "feature selection",
    "highlight extraction": "feature extraction",
    "highlight choice": "feature selection",
    "dimensionality decrease": "dimensionality reduction",
    "key segment investigation": "principal component analysis",
    "head segment examination": "principal component analysis",
    "k-implies grouping": "k-means clustering",
    "k-implies bunching": "k-means clustering",
    "order exactness": "classification accuracy",
    "disarray lattice": "confusion matrix",
    "disarray grid": "confusion matrix",
    "collector working trademark": "receiver operating characteristic",
    "area under the roc bend": "area under the roc curve",
    "leave-one-out cross-approval": "leave-one-out cross-validation",
    "cross approval": "cross validation",
    "slope plunge": "gradient descent",
    "stochastic slope plunge": "stochastic gradient descent",
    "back engendering": "backpropagation",
    "back proliferation": "backpropagation",
    "convolutional neural organization": "convolutional neural network",
    "intermittent neural organization": "recurrent neural network",
    "long brief-term memory": "long short-term memory",
    "long short term memory organizations": "long short-term memory networks",
    "generative ill-disposed": "generative adversarial",
    "generative antagonistic": "generative adversarial",
    "fortification learning": "reinforcement learning",
    "move learning": "transfer learning",
    "united learning": "federated learning",
    "characteristic language handling": "natural language processing",
    "regular language handling": "natural language processing",
    "opinion investigation": "sentiment analysis",
    "supposition examination": "sentiment analysis",
    "content mining": "text mining",
    "data recovery": "information retrieval",
    "information base": "database",
    "information pretreatment": "data preprocessing",
    "information expansion": "data augmentation",
    "dulbecco's changed eagle's medium": "dulbecco's modified eagle's medium",
    "fetal cow-like serum": "fetal bovine serum",
    "fetal ox-like serum": "fetal bovine serum",
    "phosphate cradle saline": "phosphate buffered saline",
    "phosphate-cradled saline": "phosphate buffered saline",
    "room temperature": "room temperature",  # skipped by self-filter
    "standard deviation": "standard deviation",  # skipped by self-filter
    "understudy's t-test": "student's t-test",
    "understudy t-test": "student's t-test",
    "mann-whitney u-test": "mann-whitney u-test",  # skipped
    "measurable centrality": "statistical significance",
    "factual importance": "statistical significance",
    "factual investigation": "statistical analysis",
    "measurable examination": "statistical analysis",
    "p-esteem": "p-value",
    "t-esteem": "t-value",
    "r-esteem": "r-value",
    "f-esteem": "f-value",
    "z-esteem": "z-value",
    "certainty stretch": "confidence interval",
    "certainty interim": "confidence interval",
    "chances proportion": "odds ratio",
    "danger proportion": "hazard ratio",
    "endurance examination": "survival analysis",
    "kaplan-meier endurance": "kaplan-meier survival",
    "cox relative perils": "cox proportional hazards",
    "relapse examination": "regression analysis",
    "strategic relapse": "logistic regression",
    "direct relapse": "linear regression",
    "various relapse": "multiple regression",
    "examination of fluctuation": "analysis of variance",
    "investigation of difference": "analysis of variance",
    "chi-square test": "chi-square test",  # skipped
    "pearson relationship": "pearson correlation",
    "spearman relationship": "spearman correlation",
    "connection coefficient": "correlation coefficient",
    "relationship coefficient": "correlation coefficient",
    "clinical preliminaries": "clinical trials",
    "randomized controlled preliminary": "randomized controlled trial",
    "meticulous survey": "systematic review",
    "orderly survey": "systematic review",
    "meta-examination": "meta-analysis",
    "case-control study": "case-control study",  # skipped
    "companion study": "cohort study",
    "cross-sectional examination": "cross-sectional study",
    "review examination": "retrospective study",
    "planned examination": "prospective study",
    "educated assent": "informed consent",
    "moral endorsement": "ethical approval",
    "morals board of trustees": "ethics committee",
    "institutional audit board": "institutional review board",
    "creature tests": "animal experiments",
    "creature models": "animal models",
    "guinea pig": "guinea pig",  # skipped
    "naked mice": "nude mice",
    "bare mice": "nude mice",
    "knockout mice": "knockout mice",  # skipped
    "transgenic mice": "transgenic mice",  # skipped
    "tissue culture": "tissue culture",  # skipped
    "undeveloped organisms": "embryos",
    "undeveloped cells": "stem cells",
    "immature microorganisms": "stem cells",
    "mesenchymal foundational microorganisms": "mesenchymal stem cells",
    "early stage undifferentiated organisms": "embryonic stem cells",
    "incited pluripotent undifferentiated organisms": "induced pluripotent stem cells",
    "circulatory framework": "circulatory system",
    "sensory system": "nervous system",
    "focal sensory system": "central nervous system",
    "fringe sensory system": "peripheral nervous system",
    "safe framework": "immune system",
    "insusceptible framework": "immune system",
    "insusceptible reaction": "immune response",
    "insusceptible cells": "immune cells",
    "resistant checkpoint": "immune checkpoint",
    "safe checkpoint": "immune checkpoint",
    "gut microbiota": "gut microbiota",  # skipped
    "digestive tract microbiota": "gut microbiota",
    "blood cerebrum boundary": "blood-brain barrier",
    "blood-mind hindrance": "blood-brain barrier",
    "blood-cerebrum hindrance": "blood-brain barrier",
    "myocardial localized necrosis": "myocardial infarction",
    "cerebral localized necrosis": "cerebral infarction",
    "ischemia-reperfusion damage": "ischemia-reperfusion injury",
    "intense kidney damage": "acute kidney injury",
    "intense lung damage": "acute lung injury",
    "ongoing kidney infection": "chronic kidney disease",
    "constant obstructive aspiratory": "chronic obstructive pulmonary",
    "coronary supply route": "coronary artery",
    "pulse": "pulse",  # skipped
    "circulatory strain": "blood pressure",
    "hypertension": "hypertension",  # skipped
    "glucose levels": "blood glucose levels",
    "cholesterol": "cholesterol",  # skipped
    "fatty oils": "triglycerides",
    "lipid digestion": "lipid metabolism",
    "glucose digestion": "glucose metabolism",
    "vitality digestion": "energy metabolism",
    "mitochondrial brokenness": "mitochondrial dysfunction",
    "endothelial brokenness": "endothelial dysfunction",
    "erectile brokenness": "erectile dysfunction",
    "subjective hindrance": "cognitive impairment",
    "psychological impedance": "cognitive impairment",
    "neurodegenerative sicknesses": "neurodegenerative diseases",
    "mental meltdown": "nervous breakdown",
    "melancholy": "melancholy",  # skipped
    "uneasiness issue": "anxiety disorder",
    "bipolar confusion": "bipolar disorder",
    "chemical imbalance": "autism",
    "mental imbalance range": "autism spectrum",
    "post-horrendous pressure": "post-traumatic stress",
    "rest apnea": "sleep apnea",
    "rest quality": "sleep quality",
    "personal satisfaction": "quality of life",
    "general wellbeing": "public health",
    "emotional well-being": "mental health",
    "wellbeing administrations": "health services",
    "medicinal services": "health care",
    "human services framework": "healthcare system",
    "electronic wellbeing records": "electronic health records",
    "tele-medication": "telemedicine",
    "wearable gadgets": "wearable devices",
    "portable applications": "mobile applications",
    "versatile registering": "mobile computing",
    "edge registering": "edge computing",
    "dispersed registering": "distributed computing",
    "equal registering": "parallel computing",
    "quantum registering": "quantum computing",
    "superior registering": "high-performance computing",
    "man-made consciousness": "artificial intelligence",
    "man-made brainpower": "artificial intelligence",
    "machine insight": "machine intelligence",
    "computational insight": "computational intelligence",
    "swarm insight": "swarm intelligence",
    "molecule swarm enhancement": "particle swarm optimization",
    "subterranean insect settlement": "ant colony",
    "bumble bee province": "artificial bee colony",
    "recreated tempering": "simulated annealing",
    "differential advancement": "differential evolution",
    "hereditary programming": "genetic programming",
    "developmental calculation": "evolutionary algorithm",
    "multi-objective improvement": "multi-objective optimization",
    "curved enhancement": "convex optimization",
    "straight programming": "linear programming",
    "whole number programming": "integer programming",
    "dynamic writing computer programs": "dynamic programming",
    "recreation results": "simulation results",
    "exploratory results": "experimental results",
    "trial results": "experimental results",
    "mathematical results": "numerical results",
    "hypothetical investigation": "theoretical analysis",
    "execution assessment": "performance evaluation",
    "execution correlation": "performance comparison",
    "computational multifaceted nature": "computational complexity",
    "time multifaceted nature": "time complexity",
    "space multifaceted nature": "space complexity",
    "union speed": "convergence speed",
    "assembly rate": "convergence rate",
    "worldwide ideal": "global optimum",
    "neighborhood ideal": "local optimum",
    "work capacity": "objective function",
    "wellness work": "fitness function",
    "misfortune work": "loss function",
    "cost work": "cost function",
    "enactment work": "activation function",
    "piece work": "kernel function",
    "move work": "transfer function",
    "likelihood thickness work": "probability density function",
    "total dispersion work": "cumulative distribution function",
    "typical dissemination": "normal distribution",
    "gaussian dissemination": "gaussian distribution",
    "uniform conveyance": "uniform distribution",
    "exponential dissemination": "exponential distribution",
    "poisson dissemination": "poisson distribution",
    "binomial dissemination": "binomial distribution",
    "markov chain": "markov chain",  # skipped
    "shrouded markov model": "hidden markov model",
    "bayesian organization": "bayesian network",
    "choice tree": "decision tree",
    "choice trees": "decision trees",
    "helped trees": "boosted trees",
    "angle boosting": "gradient boosting",
    "outrageous angle boosting": "extreme gradient boosting",
    "k-closest neighbor": "k-nearest neighbor",
    "k-closest neighbors": "k-nearest neighbors",
    "bolster vector relapse": "support vector regression",
    "essential segment investigation": "principal component analysis",
    "autonomous segment investigation": "independent component analysis",
    "direct discriminant examination": "linear discriminant analysis",
    "particular worth disintegration": "singular value decomposition",
    "wavelet change": "wavelet transform",
    "discrete wavelet change": "discrete wavelet transform",
    "persistent wavelet change": "continuous wavelet transform",
    "quick fourier change": "fast fourier transform",
    "discrete fourier change": "discrete fourier transform",
    "discrete cosine change": "discrete cosine transform",
    "kalman channel": "kalman filter",
    "stretched out kalman channel": "extended kalman filter",
    "molecule channel": "particle filter",
    "middle channel": "median filter",
    "gaussian channel": "gaussian filter",
    "low-pass channel": "low-pass filter",
    "high-pass channel": "high-pass filter",
    "band-pass channel": "band-pass filter",
    "versatile channel": "adaptive filter",
    "clamor decrease": "noise reduction",
    "commotion decrease": "noise reduction",
    "commotion evacuation": "noise removal",
    "clamor cancellation": "noise cancellation",
    "top sign to-commotion proportion": "peak signal-to-noise ratio",
    "basic closeness list": "structural similarity index",
    "optical character acknowledgment": "optical character recognition",
    "regular language age": "natural language generation",
    "machine interpretation": "machine translation",
    "neural machine interpretation": "neural machine translation",
    "data extraction": "information extraction",
    "named substance acknowledgment": "named entity recognition",
    "discourse synthesis": "speech synthesis",
    "pc vision": "computer vision",
    "expanded reality": "augmented reality",
    "generated reality": "virtual reality",
    "blended reality": "mixed reality",
    "computerized twin": "digital twin",
    "independent vehicles": "autonomous vehicles",
    "self-driving vehicles": "self-driving cars",
    "automated elevated vehicle": "unmanned aerial vehicle",
    "unmanned elevated vehicle": "unmanned aerial vehicle",
    "mechanical autonomy": "robotics",
    "modern web of things": "industrial internet of things",
    "digital-physical frameworks": "cyber-physical systems",
    "5g remote organizations": "5g wireless networks",
    "radio recurrence recognizable proof": "radio frequency identification",
    "remote force exchange": "wireless power transfer",
    "unmistakable light correspondence": "visible light communication",
    "optical fiber correspondence": "optical fiber communication",
    "satellite correspondence": "satellite communication",
    "submerged acoustic": "underwater acoustic",
    "subjective radio": "cognitive radio",
    "range detecting": "spectrum sensing",
    "range portion": "spectrum allocation",
    "asset assignment": "resource allocation",
    "burden adjusting": "load balancing",
    "clog control": "congestion control",
    "steering convention": "routing protocol",
    "directing convention": "routing protocol",
    "bundle misfortune": "packet loss",
    "parcel conveyance proportion": "packet delivery ratio",
    "start to finish delay": "end-to-end delay",
    "nature of administration": "quality of service",
    "nature of experience": "quality of experience",
    "framework throughput": "system throughput",
    "organize lifetime": "network lifetime",
    "vitality effectiveness": "energy efficiency",
    "battery duration": "battery life",
    "lithium-particle battery": "lithium-ion battery",
    "lithium-particle batteries": "lithium-ion batteries",
    "super-capacitor": "supercapacitor",
    "energy unit": "fuel cell",
    "power module": "fuel cell",
    "hydrogen creation": "hydrogen production",
    "carbon catch": "carbon capture",
    "carbon impressions": "carbon footprint",
    "ozone depleting substances": "greenhouse gases",
    "environmental change": "climate change",
    "a worldwide temperature alteration": "global warming",
    "practical advancement": "sustainable development",
    "roundabout economy": "circular economy",
    "squander the executives": "waste management",
    "wastewater treatment": "wastewater treatment",  # skipped
    "overwhelming metals": "heavy metals",
    "overwhelming metal": "heavy metal",
    "substantial metals": "heavy metals",
    "substantial metal": "heavy metal",
    "water decontamination": "water purification",
    "air contamination": "air pollution",
    "soil contamination": "soil pollution",
    "water contamination": "water pollution",
    "clamor contamination": "noise pollution",
    "particulate issue": "particulate matter",
    "unstable natural mixes": "volatile organic compounds",
    "persevering natural toxins": "persistent organic pollutants",
    "microbial network": "microbial community",
    "biochemical oxygen interest": "biochemical oxygen demand",
    "synthetic oxygen interest": "chemical oxygen demand",
    "disintegrated oxygen": "dissolved oxygen",
    "photocatalytic debasement": "photocatalytic degradation",
    "photocatalytic corruption": "photocatalytic degradation",
    "adsorption limit": "adsorption capacity",
    "adsorption isotherm": "adsorption isotherm",  # skipped
    "langmuir isotherm": "langmuir isotherm",  # skipped
    "freundlich isotherm": "freundlich isotherm",  # skipped
    "pseudo-second-request": "pseudo-second-order",
    "actuated carbon": "activated carbon",
    "enacted carbon": "activated carbon",
    "graphene oxide": "graphene oxide",  # skipped
    "decreased graphene oxide": "reduced graphene oxide",
    "carbon nanotubes": "carbon nanotubes",  # skipped
    "single-walled carbon nanotubes": "single-walled carbon nanotubes",  # skipped
    "metal-natural structures": "metal-organic frameworks",
    "metal-natural systems": "metal-organic frameworks",
    "titanium dioxide": "titanium dioxide",  # skipped
    "zinc oxide": "zinc oxide",  # skipped
    "silver nanoparticles": "silver nanoparticles",  # skipped
    "gold nanoparticles": "gold nanoparticles",  # skipped
    "attractive nanoparticles": "magnetic nanoparticles",
    "quantum spots": "quantum dots",
    "carbon specks": "carbon dots",
    "electrochemical sensors": "electrochemical sensors",  # skipped
    "cyclic voltammetry": "cyclic voltammetry",  # skipped
    "electrochemical impedance spectroscopy": "electrochemical impedance spectroscopy",  # skipped
    "brittle crack": "brittle fracture",
    "pliable quality": "tensile strength",
    "compressive quality": "compressive strength",
    "flexural quality": "flexural strength",
    "yield quality": "yield strength",
    "versatile modulus": "elastic modulus",
    "youthful's modulus": "young's modulus",
    "crack sturdiness": "fracture toughness",
    "weakness life": "fatigue life",
    "erosion opposition": "corrosion resistance",
    "wear opposition": "wear resistance",
    "warm extension": "thermal expansion",
    "warm opposition": "thermal resistance",
    "warm protection": "thermal insulation",
    "fire retardancy": "flame retardancy",
    "fire resistant": "flame retardant",
    "mechanical properties": "mechanical properties",  # skipped
    "finite component investigation": "finite element analysis",
    "limited component investigation": "finite element analysis",
    "limited component strategy": "finite element method",
    "computational liquid elements": "computational fluid dynamics",
    "laminar stream": "laminar flow",
    "violent stream": "turbulent flow",
    "choppy stream": "turbulent flow",
    "limit conditions": "boundary conditions",
    "starting conditions": "initial conditions",
    "warmth move coefficient": "heat transfer coefficient",
    "nusselt number": "nusselt number",  # skipped
    "reynolds number": "reynolds number",  # skipped
    "mass exchange": "mass transfer",
    "stage change material": "phase change material",
    "stage change materials": "phase change materials",
    "graceful chain": "supply chain",
    "inventory network": "supply chain",
    "graceful chain the executives": "supply chain management",
    "client fulfillment": "customer satisfaction",
    "client reliability": "customer loyalty",
    "upper hand": "competitive advantage",
    "basic leadership": "decision making",
    "hazard the executives": "risk management",
    "venture the executives": "project management",
    "information the executives": "knowledge management",
    "human asset the executives": "human resource management",
    "money related execution": "financial performance",
    "monetary execution": "financial performance",
    "financial exchange": "stock market",
    "securities exchange": "stock market",
    "crypto-money": "cryptocurrency",
    "digital money": "cryptocurrency",
    "advanced education": "higher education",
    "web based learning": "online learning",
    "e-realizing": "e-learning",
    "mixed learning": "blended learning",
    "understudy commitment": "student engagement",
    "scholarly execution": "academic performance",
    "showing strategies": "teaching methods",
    "educating strategies": "teaching methods",
    "area unit": "are (conjugated verb 'be')",
    "square measure": "are (conjugated verb 'be')",
    "associate in nursing": "an (paraphrased article)",
    "guy-in-the-middle": "man-in-the-middle",
    "man-in-the-middle assault": "man-in-the-middle attack",
    "fourier fourier": "fast fourier transform",
}

# Hard, strictly objective LLM assistant prompt-leakage fingerprints (L1).
# These are NOT writing-style metrics; they are literal LLM conversational artifacts in manuscripts.
LLM_LEAKAGE_PATTERNS: list[tuple[str, str, re.Pattern[str]]] = [
    (
        "LLM_CERTAINLY_HERE_IS",
        "Conversational LLM response prefix ('Certainly, here is/are...')",
        re.compile(r"\bcertainly,\s+here(?:'s|\s+is|\s+are)\b", re.IGNORECASE),
    ),
    (
        "LLM_AS_AN_AI_MODEL",
        "Self-identifying LLM disclaimer ('As an AI language model...')",
        re.compile(r"\bas\s+an\s+(?:ai|artificial\s+intelligence)(?:\s+language)?\s+model\b", re.IGNORECASE),
    ),
    (
        "LLM_REGENERATE_RESPONSE",
        "ChatGPT UI button artifact ('Regenerate response')",
        re.compile(r"\bregenerate\s+response\b", re.IGNORECASE),
    ),
    (
        "LLM_CANNOT_FULFILL",
        "LLM refusal boilerplate ('I cannot fulfill this request')",
        re.compile(r"\bi\s+(?:cannot|can't|am\s+unable\s+to)\s+fulfill\s+this\s+request\b", re.IGNORECASE),
    ),
    (
        "LLM_SORRY_AS_AN_AI",
        "LLM apology/refusal disclaimer ('I'm sorry, as an AI...')",
        re.compile(r"\bi(?:'m|\s+am)\s+sorry,?\s+(?:but\s+)?as\s+an\s+(?:ai|artificial\s+intelligence|language\s+model)\b", re.IGNORECASE),
    ),
    (
        "LLM_APOLOGIZE_AS_AI",
        "LLM apology disclaimer ('I apologize, but as an AI...')",
        re.compile(r"\bi\s+apologize,?\s+(?:but\s+)?as\s+an\s+(?:ai|artificial\s+intelligence|language\s+model)\b", re.IGNORECASE),
    ),
    (
        "LLM_HERE_IS_REVISED",
        "LLM editing response wrapper ('Here is a revised version/abstract/...')",
        re.compile(
            r"\bhere(?:'s|\s+is)\s+(?:a|the)\s+(?:revised|rewritten|updated|improved|paraphrased|polished|shortened|expanded|condensed)\s+"
            r"(?:version|abstract|introduction|paragraph|section|text|manuscript|summary|conclusion|draft)\b",
            re.IGNORECASE,
        ),
    ),
    (
        "LLM_SURE_HERE_IS",
        "Conversational LLM response prefix ('Sure, here is a revised/summary/...')",
        re.compile(
            r"\bsure,\s+here(?:'s|\s+is|\s+are)\s+(?:a|the)\s+(?:revised|rewritten|summary|abstract|version|draft|outline|list)\b",
            re.IGNORECASE,
        ),
    ),
    (
        "LLM_HOPE_THIS_HELPS",
        "LLM closing remark embedded in prose ('I hope this helps!')",
        re.compile(r"\bi\s+hope\s+this\s+helps[!.]", re.IGNORECASE),
    ),
    (
        "LLM_KNOWLEDGE_CUTOFF",
        "LLM training cutoff disclaimer ('my knowledge cutoff' / 'last knowledge update')",
        re.compile(
            r"\b(?:my\s+(?:last\s+)?knowledge\s+(?:cutoff|update)|i\s+do\s+not\s+have\s+access\s+to\s+real-?time\s+information)\b",
            re.IGNORECASE,
        ),
    ),
    (
        "LLM_FEEL_FREE_TO_ASK",
        "LLM assistant sign-off ('Feel free to ask/let me know if you need more...')",
        re.compile(
            r"\bfeel\s+free\s+to\s+(?:ask|let\s+me\s+know)\s+if\s+you\s+(?:need|have)\s+(?:any\s+)?(?:more|further|additional)\b",
            re.IGNORECASE,
        ),
    ),
    (
        "LLM_PLEASE_PROVIDE_TEXT",
        "LLM missing-input prompt ('Please provide the text/abstract you would like me to...')",
        re.compile(
            r"\bplease\s+provide\s+the\s+(?:text|abstract|manuscript|article|paragraph)\s+you\s+would\s+like\s+me\s+to\b",
            re.IGNORECASE,
        ),
    ),
]

# Meta-science markers indicating the paper itself *studies* tortured phrases / papermills / LLM leftovers.
_META_SCIENCE_TITLE_RE = re.compile(
    r"\b(?:tortured\s+phrases?|problematic\s+paper\s+screener|paper\s*mills?|paraphrasing\s+tools?|"
    r"synonym\s+replacement|automated\s+paraphrasing|chatgpt\s+leftovers?|llm\s+fingerprints?|"
    r"tortured\s+acronyms?|scientific\s+integrity|predatory\s+journals?|retraction\s+watch)\b",
    re.IGNORECASE,
)
_META_SCIENCE_BODY_MARKERS: list[tuple[str, re.Pattern[str]]] = [
    ("tortured_phrase_term", re.compile(r"\btortured\s+phrases?\b", re.IGNORECASE)),
    ("pps_name", re.compile(r"\bproblematic\s+paper\s+screener\b", re.IGNORECASE)),
    ("cabanac_magazinov", re.compile(r"\b(?:cabanac|magazinov)\b", re.IGNORECASE)),
    ("paper_mill_study", re.compile(r"\bpaper\s*mills?\b", re.IGNORECASE)),
    ("spinbot_paraphraser", re.compile(r"\b(?:spinbot|quillbot|automated\s+paraphrasing\s+tools?)\b", re.IGNORECASE)),
    ("llm_leftover_study", re.compile(r"\b(?:llm\s+prompt\s+leakage|chatgpt\s+phrases?|regenerate\s+response\s+in\s+scientific)\b", re.IGNORECASE)),
]


@dataclass
class PhraseHit:
    phrase: str
    canonical_term: str
    count: int
    contexts: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class LLMLeakageHit:
    code: str
    description: str
    matched_text: str
    count: int
    contexts: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def _normalize_for_scan(text: str) -> str:
    """Normalize punctuation/quotes/whitespace for consistent phrase matching."""
    s = text.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"')
    s = s.replace("\u2013", "-").replace("\u2014", "-").replace("\u00a0", " ")
    # Collapse hyphenated line breaks from PDF extraction (e.g., "counter-\nfeit" -> "counterfeit")
    s = re.sub(r"([a-zA-Z])-\s*\n\s*([a-zA-Z])", r"\1\2", s)
    s = re.sub(r"\s+", " ", s)
    return s


def _is_entry_clean(tortured: str, correct: str) -> bool:
    """Filter out scraper artifacts where the 'tortured' string is actually the canonical scientific term."""
    t = _normalize_for_scan(tortured).strip().lower()
    c = _normalize_for_scan(correct).strip().lower()
    if len(t) < 8 or " " not in t:
        return False
    if t in AMBIGUOUS_OR_VALID_BLOCKLIST:
        return False
    if t == c or t in c:
        return False
    t_toks = set(re.findall(r"[a-z]+", t))
    c_toks = set(re.findall(r"[a-z]+", c))
    if not t_toks or len(t_toks) < 2:
        return False
    # If every lexical word in `tortured` is already inside `correct`, it's not a synonym substitution
    if t_toks.issubset(c_toks):
        return False
    return True


def load_pps_dictionary(json_path: str | Path | None = None) -> tuple[dict[str, str], dict[str, Any]]:
    """Load and sanitize the PPS tortured phrases dictionary (with built-in fallback)."""
    candidates: list[Path] = []
    if json_path is not None:
        candidates.append(Path(json_path))
    else:
        candidates.append(resolve_default_data_dir() / "pps_tortured_phrases.json")
        candidates.append(Path(__file__).resolve().parent / "data" / "pps_tortured_phrases.json")

    loaded: dict[str, str] = {}
    meta: dict[str, Any] = {"source": "builtin_core", "raw_entries": 0, "filtered_out": 0}

    chosen = next((p for p in candidates if p.exists()), None)
    if chosen is not None:
        raw_obj = json.loads(chosen.read_text(encoding="utf-8"))
        entries = raw_obj.get("phrases", []) if isinstance(raw_obj, dict) else raw_obj
        raw_cnt = len(entries)
        filtered_out = 0
        for item in entries:
            if not isinstance(item, dict):
                continue
            t = _normalize_for_scan(str(item.get("tortured") or "")).strip().lower()
            c = str(item.get("correct") or "").strip()
            if _is_entry_clean(t, c):
                loaded[t] = c
            else:
                filtered_out += 1
        meta = {
            "source": str(chosen),
            "upstream_source": raw_obj.get("source") if isinstance(raw_obj, dict) else "PPS",
            "last_updated": raw_obj.get("lastUpdated") if isinstance(raw_obj, dict) else None,
            "license": raw_obj.get("license") if isinstance(raw_obj, dict) else "CC BY 4.0",
            "raw_entries": raw_cnt,
            "filtered_out": filtered_out,
        }

    # Merge built-in core entries so canonical phrases are always present
    for t_raw, c_raw in BUILTIN_CORE_TORTURED_PHRASES.items():
        t = _normalize_for_scan(t_raw).strip().lower()
        if t not in loaded and _is_entry_clean(t, c_raw):
            loaded[t] = c_raw

    meta["active_phrases"] = len(loaded)
    return loaded, meta


class TorturedAIScanner:
    """Aho-Corasick tortured phrase scanner + hard LLM prompt-leakage detector."""

    def __init__(self, pps_json_path: str | Path | None = None) -> None:
        self.phrases, self.dict_meta = load_pps_dictionary(pps_json_path)
        self._automaton = None
        self._fallback_regex = None

        if ahocorasick is not None:
            auto = ahocorasick.Automaton()
            for phrase, canonical in self.phrases.items():
                auto.add_word(phrase, (phrase, canonical))
            auto.make_automaton()
            self._automaton = auto
            self.engine = "pyahocorasick"
        else:  # pragma: no cover
            sorted_phrases = sorted(self.phrases.keys(), key=len, reverse=True)
            pattern = r"\b(?:" + "|".join(re.escape(p) for p in sorted_phrases) + r")\b"
            self._fallback_regex = re.compile(pattern, re.IGNORECASE)
            self.engine = "compiled_regex"

    @staticmethod
    def _detect_meta_science(text: str, title: Optional[str] = None) -> tuple[bool, list[str]]:
        """Detect whether a paper is itself a meta-science study discussing tortured phrases."""
        reasons: list[str] = []
        if title and _META_SCIENCE_TITLE_RE.search(title):
            reasons.append(f"title_matches_meta_science:{_META_SCIENCE_TITLE_RE.search(title).group(0)}")
            return True, reasons

        body_hits: list[str] = []
        for name, pat in _META_SCIENCE_BODY_MARKERS:
            if pat.search(text):
                body_hits.append(name)

        # Require either explicit "tortured phrase(s)" term OR >= 2 distinct meta-science markers
        if "tortured_phrase_term" in body_hits or "pps_name" in body_hits:
            return True, body_hits
        if len(body_hits) >= 2:
            return True, body_hits
        return False, body_hits

    @staticmethod
    def _extract_snippet(text: str, start: int, end: int, radius: int = 80) -> str:
        s = max(0, start - radius)
        e = min(len(text), end + radius)
        snippet = text[s:e].strip()
        if s > 0:
            snippet = "..." + snippet
        if e < len(text):
            snippet = snippet + "..."
        return snippet

    @staticmethod
    def _is_word_boundary(text: str, start: int, end: int) -> bool:
        left_ok = start == 0 or not (text[start - 1].isalnum() or text[start - 1] == "_")
        right_ok = end >= len(text) or not (text[end].isalnum() or text[end] == "_")
        return left_ok and right_ok

    def scan_text(
        self,
        text: str,
        title: Optional[str] = None,
        respect_meta_science_exemption: bool = True,
    ) -> dict[str, Any]:
        """Scan text for PPS tortured phrases and hard LLM prompt-leakage fingerprints."""
        t0 = time.perf_counter()
        norm_text = _normalize_for_scan(text or "")
        lower_text = norm_text.lower()

        is_meta, meta_reasons = self._detect_meta_science(norm_text, title=title)

        # 1. Scan Tortured Phrases (O(N) via Aho-Corasick)
        raw_hits: dict[str, PhraseHit] = {}
        if self._automaton is not None:
            for end_idx, (phrase, canonical) in self._automaton.iter(lower_text):
                start_idx = end_idx - len(phrase) + 1
                end_excl = end_idx + 1
                if not self._is_word_boundary(lower_text, start_idx, end_excl):
                    continue
                if phrase not in raw_hits:
                    raw_hits[phrase] = PhraseHit(phrase=phrase, canonical_term=canonical, count=0)
                hit = raw_hits[phrase]
                hit.count += 1
                if len(hit.contexts) < 3:
                    hit.contexts.append(self._extract_snippet(norm_text, start_idx, end_excl))
        elif self._fallback_regex is not None:  # pragma: no cover
            for m in self._fallback_regex.finditer(lower_text):
                phrase = m.group(0)
                canonical = self.phrases.get(phrase, "")
                if phrase not in raw_hits:
                    raw_hits[phrase] = PhraseHit(phrase=phrase, canonical_term=canonical, count=0)
                hit = raw_hits[phrase]
                hit.count += 1
                if len(hit.contexts) < 3:
                    hit.contexts.append(self._extract_snippet(norm_text, m.start(), m.end()))

        tortured_list = sorted(raw_hits.values(), key=lambda h: (-h.count, h.phrase))

        # 2. Scan Hard LLM Prompt-Leakage Fingerprints
        llm_hits: list[LLMLeakageHit] = []
        for code, desc, pat in LLM_LEAKAGE_PATTERNS:
            matches = list(pat.finditer(norm_text))
            if matches:
                contexts = [self._extract_snippet(norm_text, m.start(), m.end()) for m in matches[:3]]
                llm_hits.append(
                    LLMLeakageHit(
                        code=code,
                        description=desc,
                        matched_text=matches[0].group(0),
                        count=len(matches),
                        contexts=contexts,
                    )
                )

        # 3. Build Evidence-Graded Flags
        exempted = bool(respect_meta_science_exemption and is_meta)
        flags: list[dict[str, Any]] = []

        effective_tortured = [] if exempted else tortured_list
        if effective_tortured:
            distinct_cnt = len(effective_tortured)
            total_occ = sum(h.count for h in effective_tortured)
            lvl = LEVEL_L1 if (distinct_cnt >= 2 or total_occ >= 4) else LEVEL_L2
            code = "TORTURED_PHRASES_MULTIPLE" if distinct_cnt >= 2 else "TORTURED_PHRASE_DETECTED"
            flags.append(
                {
                    "level": lvl,
                    "code": code,
                    "message": (
                        f"Detected {distinct_cnt} distinct PPS tortured phrase(s) "
                        f"({total_occ} total occurrences): "
                        + ", ".join(f"'{h.phrase}' (-> {h.canonical_term})" for h in effective_tortured[:5])
                    ),
                    "evidence": {
                        "distinct_phrases": distinct_cnt,
                        "total_occurrences": total_occ,
                        "phrases": [h.to_dict() for h in effective_tortured[:20]],
                    },
                }
            )

        effective_llm = [] if (exempted and "llm_leftover_study" in meta_reasons) else llm_hits
        for lh in effective_llm:
            flags.append(
                {
                    "level": LEVEL_L1,
                    "code": lh.code,
                    "message": f"Hard LLM prompt-leakage artifact detected: '{lh.matched_text}' ({lh.description}).",
                    "evidence": lh.to_dict(),
                }
            )

        elapsed_ms = round((time.perf_counter() - t0) * 1000, 3)
        return {
            "engine": self.engine,
            "dictionary_active_phrases": self.dict_meta["active_phrases"],
            "scanned_chars": len(norm_text),
            "elapsed_ms": elapsed_ms,
            "is_meta_science_exempt": exempted,
            "meta_science_markers": meta_reasons,
            "summary": {
                "tortured_distinct_count": len(effective_tortured),
                "tortured_total_occurrences": sum(h.count for h in effective_tortured),
                "raw_tortured_distinct_count": len(tortured_list),
                "llm_leakage_distinct_count": len(effective_llm),
                "llm_leakage_total_occurrences": sum(h.count for h in effective_llm),
                "total_flags": len(flags),
                "l1_flags": sum(1 for f in flags if f["level"] == LEVEL_L1),
                "l2_flags": sum(1 for f in flags if f["level"] == LEVEL_L2),
            },
            "tortured_hits": [h.to_dict() for h in effective_tortured],
            "raw_tortured_hits_if_exempt": [h.to_dict() for h in tortured_list] if exempted else [],
            "llm_leakage_hits": [h.to_dict() for h in effective_llm],
            "flags": flags,
        }

    def scan_file(
        self,
        file_path: str | Path,
        respect_meta_science_exemption: bool = True,
    ) -> dict[str, Any]:
        """Scan a PDF, JATS XML, or plain-text file."""
        p = Path(file_path)
        suf = p.suffix.lower()
        title = None
        if suf == ".pdf":
            text = extract_text_from_pdf(p)
        elif suf in {".xml", ".nxml", ".jats"}:
            meta = extract_text_from_jats(p)
            text = meta["full_text"]
            title = meta["title"]
        else:
            text = p.read_text(encoding="utf-8", errors="replace")

        res = self.scan_text(text, title=title, respect_meta_science_exemption=respect_meta_science_exemption)
        res["input_file"] = str(p)
        return res


def main() -> None:
    parser = argparse.ArgumentParser(description="PPS Tortured Phrases & Hard LLM Prompt-Leakage Scanner")
    parser.add_argument("--input", type=Path, help="Input PDF, JATS XML, or text file")
    parser.add_argument("--text", help="Direct text snippet to scan")
    parser.add_argument("--title", help="Optional article title for meta-science check")
    parser.add_argument("--pps-json", type=Path, default=None, help="Path to pps_tortured_phrases.json")
    parser.add_argument("--no-meta-exempt", action="store_true", help="Disable meta-science exemption")
    parser.add_argument("--out", type=Path, default=None, help="Optional output JSON report path")
    args = parser.parse_args()

    scanner = TorturedAIScanner(pps_json_path=args.pps_json)
    if args.input:
        report = scanner.scan_file(args.input, respect_meta_science_exemption=not args.no_meta_exempt)
    elif args.text is not None:
        report = scanner.scan_text(args.text, title=args.title, respect_meta_science_exemption=not args.no_meta_exempt)
    else:
        parser.error("Provide either --input or --text")
        return

    out_str = json.dumps(report, indent=2, ensure_ascii=False)
    if args.out:
        args.out.write_text(out_str, encoding="utf-8")
        print(f"Saved report to {args.out}")
    else:
        print(out_str)


if __name__ == "__main__":
    main()

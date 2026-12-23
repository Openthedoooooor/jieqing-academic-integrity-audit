import sys
for line in open('/home/auditor/audit_BH9_primers_w2_moesm/armB_wave2.blast.tsv'):
    p = line.rstrip('\n').split('\t')
    if p[0] in ('q20','q21','q8','q22','q23','q24','q25','q26','q27') and float(p[2])>=90 and int(p[3])>=16:
        print(p[0], p[1], p[2]+'%', p[3]+'/'+p[12], 'mm='+p[4], p[13], p[14][:110])

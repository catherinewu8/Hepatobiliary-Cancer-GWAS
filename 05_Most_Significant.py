#! /usr/bin/python3
import sys

# This program returns the top SNPs, based on user input, with the most significant p-values given a GWAS table

# Specify user input with usage statement
if len(sys.argv)!=4:
	print ('This program returns the top SNPs with the most significant p-values given a GWAS table\nUsage: 05_Most_Significant.py input_file_name output_file_name #Values\n05_Most_Significant.py BTC_GWAS_Cleaned.tsv BTC_Sig_SNPs.txt 5')
	sys.exit()
else:
	InfileName=sys.argv[1]
	OutfileName=sys.argv[2]
	top=int(sys.argv[3])

# Make a list of SNPs with the most significant p-values
MostSig = list()
Infile = open(InfileName, "r")
pos = 0
for line in Infile:
	Columns = line.strip().split("\t")
	if Columns[0] == "SNPS":
		pos = Columns.index("P-VALUE")
		Header = Columns
		continue
	if len(MostSig) < top:
		MostSig.append(Columns)
		continue
	else:
		MostSig.sort(key=lambda row: float(row[pos]))
		if Columns in MostSig:
			continue
		elif float(Columns[pos]) < float(MostSig[-1][pos]):
			MostSig[-1] = Columns
			continue
Infile.close()

# Write significant SNPs to the outfile
Outfile = open(OutfileName, "wt")
Outstring = "\t".join(Header)+"\n"
Outfile.write(Outstring)
for i in range(len(MostSig)):
	Outstring = "\t".join(MostSig[i])+"\n"
	Outfile.write(Outstring)
Outfile.close()

print("Complete. Check output file.")
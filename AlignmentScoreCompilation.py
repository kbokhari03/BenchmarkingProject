import sys #import libraries for command line
import argparse #import library for arg parse
from itertools import chain

#function to parse command line arguments
def check_arg(args=None):
    parser = argparse.ArgumentParser(description="<append description of what script does>")
    parser.add_argument("-i", "--input",
    help="input file",
    required=True)
    parser.add_argument("-o", "--output",
    help="output file",
    required=True)
    return parser.parse_args(args)

#retrieve command line arguments
arguments = check_arg(sys.argv[1:])
infile = arguments.input
outfile = arguments.output

#handle to access file and turn it into a list 
with open(infile, "r") as handle:
    fileContent = [line.strip() for line in handle]

#create empty list of IDs
idList = []


#initalize lists for each aligner and catergory
RV11omegaList = []
RV11kalignList = []
RV11muscleList = []
RV11maaftList = []

RV12omegaList = []
RV12kalignList = []
RV12muscleList = []
RV12maaftList = []

RV20omegaList = []
RV20kalignList = []
RV20muscleList = []
RV20maaftList = []

RV30omegaList = []
RV30kalignList = []
RV30muscleList = []
RV30maaftList = []

RV40omegaList = []
RV40kalignList = []
RV40muscleList = []
RV40maaftList = []

RV50omegaList = []
RV50kalignList = []
RV50muscleList = []
RV50maaftList = []

RV100omegaList = []
RV100kalignList = []
RV100muscleList = []
RV100maaftList = []

RV911omegaList = []
RV911kalignList = []
RV911muscleList = []
RV911maaftList = []

RV912omegaList = []
RV912kalignList = []
RV912muscleList = []
RV912maaftList = []

RV913omegaList = []
RV913kalignList = []
RV913muscleList = []
RV913maaftList = []

RV921omegaList = []
RV921kalignList = []
RV921muscleList = []
RV921maaftList = []

RV931omegaList = []
RV931kalignList = []
RV931muscleList = []
RV931maaftList = []

RV941omegaList = []
RV941kalignList = []
RV941muscleList = []
RV941maaftList = []

OtheromegaList = []
OtherkalignList = []
OthermuscleList = []
OthermaaftList = []

#generate IDs for each catergory, using mapping file from website
RV11ListIDs = ["BALBS" + "0" + str(element) for element in range(10,40)]
for element in range(2,10):
    RV11ListIDs.append("BALBS" + "00" + str(element))
for element in range(438,476):
    RV11ListIDs.append("BALBS" + str(element))

RV12ListIDs = ["BALBS" + "0" + str(element) for element in range(40,84)]
for element in range(476,520):
    RV12ListIDs.append("BALBS" + str(element))

RV20ListIDs = ["BALBS" + "0" + str(element) for element in range(84,100)]
for element in range(100,125):
    RV20ListIDs.append("BALBS" + str(element))
for element in range(520,561):
    RV20ListIDs.append("BALBS" + str(element))

RV30ListIDs = ["BALBS" + str(element) for element in range(125,155)]
for element in range(561, 591):
    RV30ListIDs.append("BALBS" + str(element))

RV40ListIDs = ["BALBS" + str(element) for element in range(155,204)]

RV50ListIDs = ["BALBS" + str(element) for element in range(204,220)]
for element in range(591,606):
    RV50ListIDs.append("BALBS" + str(element))

RV100ListIDs = ["BALBS" + str(element) for element in range(220,438)]

RV911ListIDs = ["BALBS611","BALBS615","BALBS618","BALBS619","BALBS623","BALBS629","BALBS635","BALBS637","BALBS638","BALBS649","BALBS650","BALBS653","BALBS658","BALBS666","BALBS669","BALBS671"]

RV912ListIDs = ["BALBS612","BALBS622","BALBS624","BALBS626","BALBS627","BALBS628","BALBS631","BALBS634","BALBS642","BALBS645","BALBS647","BALBS651","BALBS655","BALBS656","BALBS657","BALBS663","BALBS667","BALBS670","BALBS672"]

RV913ListIDs = ["BALBS613", "BALBS614", "BALBS617", "BALBS620", "BALBS621", "BALBS625", "BALBS630", "BALBS632", "BALBS633", "BALBS636", "BALBS639", "BALBS640", "BALBS641", "BALBS644", "BALBS648", "BALBS652", "BALBS654", "BALBS659", "BALBS660", "BALBS664"]

RV921ListIDs = ["BALBS606", "BALBS646", "BALBS661"]

RV931ListIDs = ["BALBS607", "BALBS608", "BALBS609", "BALBS610", "BALBS616", "BALBS665", "BALBS668"]

RV941ListIDs = ["BALBS643", "BALBS662"]

OtherListIDs = ["BALBS" + str(element) for element in range(673,752)]

#sort ID names and aligners into each list using if/else statements
for line in fileContent:
    IDname = line.rstrip("\n").split("\t")[0]
    aligner = line.rstrip("\n").split("\t")[1]
    if IDname in RV11ListIDs and aligner == "omega":
        RV11omegaList.append(line)
    elif IDname in RV11ListIDs and aligner == "kalign":
        RV11kalignList.append(line)
    elif IDname in RV11ListIDs and aligner == "mafft":
        RV11maaftList.append(line)
    elif IDname in RV11ListIDs and aligner == "muscle":
        RV11muscleList.append(line)
    elif IDname in RV12ListIDs and aligner == "omega":
        RV12omegaList.append(line)
    elif IDname in RV12ListIDs and aligner == "kalign":
        RV12kalignList.append(line)
    elif IDname in RV12ListIDs and aligner == "mafft":
        RV12maaftList.append(line)
    elif IDname in RV12ListIDs and aligner == "muscle":
        RV12muscleList.append(line)
    elif IDname in RV20ListIDs and aligner == "omega":
        RV20omegaList.append(line)
    elif IDname in RV20ListIDs and aligner == "kalign":
        RV20kalignList.append(line)
    elif IDname in RV20ListIDs and aligner == "mafft":
        RV20maaftList.append(line)
    elif IDname in RV20ListIDs and aligner == "muscle":
        RV20muscleList.append(line)
    elif IDname in RV30ListIDs and aligner == "omega":
        RV30omegaList.append(line)
    elif IDname in RV30ListIDs and aligner == "kalign":
        RV30kalignList.append(line)
    elif IDname in RV30ListIDs and aligner == "mafft":
        RV30maaftList.append(line)
    elif IDname in RV30ListIDs and aligner == "muscle":
        RV30muscleList.append(line)
    elif IDname in RV40ListIDs and aligner == "omega":
        RV40omegaList.append(line)
    elif IDname in RV40ListIDs and aligner == "kalign":
        RV40kalignList.append(line)
    elif IDname in RV40ListIDs and aligner == "mafft":
        RV40maaftList.append(line)
    elif IDname in RV40ListIDs and aligner == "muscle":
        RV40muscleList.append(line)
    elif IDname in RV50ListIDs and aligner == "omega":
        RV50omegaList.append(line)
    elif IDname in RV50ListIDs and aligner == "kalign":
        RV50kalignList.append(line)
    elif IDname in RV50ListIDs and aligner == "mafft":
        RV50maaftList.append(line)
    elif IDname in RV50ListIDs and aligner == "muscle":
        RV50muscleList.append(line)
    elif IDname in RV100ListIDs and aligner == "omega":
        RV100omegaList.append(line)
    elif IDname in RV100ListIDs and aligner == "kalign":
        RV100kalignList.append(line)
    elif IDname in RV100ListIDs and aligner == "mafft":
        RV100maaftList.append(line)
    elif IDname in RV100ListIDs and aligner == "muscle":
        RV100muscleList.append(line)
    elif IDname in RV911ListIDs and aligner == "omega":
        RV911omegaList.append(line)
    elif IDname in RV911ListIDs and aligner == "kalign":
        RV911kalignList.append(line)
    elif IDname in RV911ListIDs and aligner == "mafft":
        RV911maaftList.append(line)
    elif IDname in RV911ListIDs and aligner == "muscle":
        RV911muscleList.append(line)   
    elif IDname in RV912ListIDs and aligner == "omega":
        RV912omegaList.append(line)
    elif IDname in RV912ListIDs and aligner == "kalign":
        RV912kalignList.append(line)
    elif IDname in RV912ListIDs and aligner == "mafft":
        RV912maaftList.append(line)
    elif IDname in RV912ListIDs and aligner == "muscle":
        RV912muscleList.append(line)   
    elif IDname in RV913ListIDs and aligner == "omega":
        RV913omegaList.append(line)
    elif IDname in RV913ListIDs and aligner == "kalign":
        RV913kalignList.append(line)
    elif IDname in RV913ListIDs and aligner == "mafft":
        RV913maaftList.append(line)
    elif IDname in RV913ListIDs and aligner == "muscle":
        RV913muscleList.append(line)   
    elif IDname in RV921ListIDs and aligner == "omega":
        RV921omegaList.append(line)
    elif IDname in RV921ListIDs and aligner == "kalign":
        RV921kalignList.append(line)
    elif IDname in RV921ListIDs and aligner == "mafft":
        RV921maaftList.append(line)
    elif IDname in RV921ListIDs and aligner == "muscle":
        RV921muscleList.append(line)   
    elif IDname in RV931ListIDs and aligner == "omega":
        RV931omegaList.append(line)
    elif IDname in RV931ListIDs and aligner == "kalign":
        RV931kalignList.append(line)
    elif IDname in RV931ListIDs and aligner == "mafft":
        RV931maaftList.append(line)
    elif IDname in RV931ListIDs and aligner == "muscle":
        RV931muscleList.append(line) 
    elif IDname in RV941ListIDs and aligner == "omega":
        RV941omegaList.append(line)
    elif IDname in RV941ListIDs and aligner == "kalign":
        RV941kalignList.append(line)
    elif IDname in RV941ListIDs and aligner == "mafft":
        RV941maaftList.append(line)
    elif IDname in RV941ListIDs and aligner == "muscle":
        RV941muscleList.append(line)   
    elif IDname in OtherListIDs and aligner == "omega":
        OtheromegaList.append(line)
    elif IDname in OtherListIDs and aligner == "kalign":
        OtherkalignList.append(line)
    elif IDname in OtherListIDs and aligner == "mafft":
        OthermaaftList.append(line)
    elif IDname in OtherListIDs and aligner == "muscle":
        OthermuscleList.append(line) 

#write outputs to output file using catergoies and IDS for T. to make graphs in R
with open(outfile,"w") as f:
    f.write("Category\t" + "ID\t" + "Aligner\t" + "Sum of Pair Score\t"+ "Column Score\t" + "\n")
    for item in chain(RV11omegaList,RV11maaftList,RV11muscleList,RV11kalignList):
        f.write("very divergent sequences (<20 percent identity)\t" + item + "\n")
    for item in chain(RV12omegaList,RV12maaftList,RV12muscleList,RV12kalignList):
        f.write("medium to divergent sequnces (20-40 percent identity)\t" + item + "\n")
    for item in chain(RV20omegaList,RV20maaftList,RV20muscleList,RV20kalignList):
        f.write("families aligned with a highly divergent orphan sequence\t" + item + "\n")
    for item in chain(RV30omegaList, RV30maaftList, RV30muscleList, RV30kalignList):
        f.write("subgroups with <25 percent residue identity between groups\t" + item + "\n")
    for item in chain(RV40omegaList, RV40maaftList, RV40muscleList, RV40kalignList):
        f.write("sequences with N/C-terminal extensions\t" + item + "\n")
    for item in chain(RV50omegaList, RV50maaftList, RV50muscleList, RV50kalignList):
        f.write("internal instertions\t" + item + "\n")
    for item in chain(RV100omegaList,RV100maaftList, RV100muscleList, RV100kalignList):
        f.write("Mix of database derived proteins\t" + item + "\n")
    for item in chain(RV911omegaList,RV911maaftList, RV911muscleList, RV911kalignList):
        f.write("Subset One: <20 percent identity\t" + item + "\n")
    for item in chain(RV912omegaList,RV912maaftList, RV912muscleList, RV912kalignList):
        f.write("Subset One: 20-40 percent identity\t" + item + "\n")
    for item in chain(RV913omegaList, RV913maaftList, RV913muscleList, RV913kalignList):
        f.write("Subset One: 40-80 percent identity\t" + item + "\n")
    for item in chain(RV921omegaList, RV921maaftList, RV921muscleList, RV921kalignList):
        f.write("Subset Two: Sequences with true positive motifs only\t" + item + "\n")
    for item in chain(RV931omegaList, RV931maaftList, RV931muscleList, RV931kalignList):
        f.write("Subset 2, sequences with true positive motifs only\t" + item + "\n")
    for item in chain(RV941omegaList, RV941maaftList, RV941muscleList, RV941kalignList):
        f.write("Subset 2, sequences with true positive motifs only\t" + item + "\n")
    for item in chain(OtheromegaList, OthermaaftList, OthermuscleList, OtherkalignList):
        f.write("Other files not able to be classified\t" + item + "\n")
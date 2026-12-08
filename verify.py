from pathlib import Path
import csv, collections, networkx as nx
D=Path(__file__).resolve().parents[1]/"data"
def read(f): return list(csv.DictReader((D/f).open(),delimiter="\t"))
def ident(x): return x["STUDY_ID"]+":"+x["SAMPLE_ID"]
a=set((D/"07_EZH2_Altered_Samples.txt").read_text().split()); u=set((D/"07_EZH2_Unaltered_Samples.txt").read_text().split())
m=read("07_EZH2_Sample_Matrix.txt"); c=read("07_EZH2_CNA_Data.txt"); v=read("07_EZH2_Mutation_Data.txt")
assert not a&u and len(a|u)==len(m)==len(c)==len(v)==996
assert a=={x["studyID:sampleId"] for x in m if x["Altered"]=="1"}
assert u=={x["studyID:sampleId"] for x in m if x["Altered"]=="0"}
assert {ident(x) for x in c}=={ident(x) for x in v}==a|u
amp={ident(x) for x in c if x["EZH2"]=="2"}; dele={ident(x) for x in c if x["EZH2"]=="-2"}; mut={ident(x) for x in v if x["EZH2"]!="WT"}
assert amp|dele|mut==a and sum(map(len,[amp,dele,mut]))==len(a)
print("Altered, total, percent, amp, deletion, mutation:",len(a),len(a|u),100*len(a)/len(a|u),len(amp),len(dele),len(mut))
e=read("STRING_interactions.tsv");g=nx.Graph();g.add_edges_from((x["#node1"],x["node2"]) for x in e)
assert len(e)==g.number_of_edges()==42 and len(g)==11
print("Nodes, edges, mean degree, clustering, min score:",len(g),g.number_of_edges(),2*g.number_of_edges()/len(g),nx.average_clustering(g),min(float(x["combined_score"]) for x in e))
r=read("11_EZH2_All_Enrichment.tsv"); assert len(r)==len({(x["#category"],x["term ID"]) for x in r})==170
for f,k in [("GO_BP","GO Process"),("GO_MF","GO Function"),("GO_CC","GO Component"),("KEGG","KEGG"),("Reactome","Reactome")]:
 assert {tuple(x.values()) for x in read("11_EZH2_"+f+".tsv")}=={tuple(v for j,v in x.items() if j!="#category") for x in r if x["#category"]==k}
assert all(float(x["false discovery rate"])<=.05 for x in r)
print(collections.Counter(x["#category"] for x in r)); print("PASS: uploaded genomic, interaction and enrichment consistency checks")

#หรือจะเช็คก่อนทำmapดี

def recurpoint(o,p,prev):
    #print(mappoint[o-1][p],mappoint[o][p])
    if o < 0 or o >= i or p<0 or p>=j:
        return 
    # if mappoint[o][p] > mappoint[o-1][p] :
    #     return
    if mappoint[o][p] > prev:
        return
    if mappoint[o][p] == '0':
        return
    current =  mappoint[o][p]
    mappoint[o][p]='0'
    
    recurpoint(o-1,p,current)
    recurpoint(o+1,p,current)
    recurpoint(o,p-1,current)
    recurpoint(o,p+1,current)
print(" *** Water Flow ***")
inp,inp2,inp3 = input("Input rows,cols/data1,data2,.../start_row,start_col : ").split("/")

#rows,cols =inp.split(",")
i,j =inp.split(",")
i = int(i)
j=int(j)
mappoint = inp2.split(",")
for r in range(len(mappoint)):
    mappoint[r] = list(mappoint[r])
#print(mappoint)
# for row in mappoint: 
#     print("".join(row))

o,p = inp3.split(",")
o = int(o)
p=int(p)
#print(mappoint)

# for m in range(i):
#     for n in range(j):
#         #recurpoint(m,n)
#         print((mappoint[m][n]),end="")
#     print()
if i > 9 or j > 9 or i < 1 or j < 1:
    #print(i,j)
    print("Error: Rows and columns must be between 1 and 9")
elif o < 0 or o >= i or p<0 or p>=j:
    print("Error: Start coordinates are out of grid bounds")
else:
    start = mappoint[o][p]
    recurpoint(o,p,start)
    #print("boo")
    for row in mappoint:
        print("".join(row)) #row = item in list

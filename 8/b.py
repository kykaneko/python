def merge(l1, l2, k):
    #mergeは統合するの意味、l2からl1に統合
    i=0
    while not(len(l2)==0):
        if i>=len(l1) or l2[0][k]>=l1[i][k]:
            l1.insert(i, l2.pop(0))
        i+=1
    #l2[0]がl1[i-1]>l2[0]>=l1[i]となるように割り込ませる
    #l2の要素がなくなれば終了
    #i>=len(l1)つまりl[len(l1)-1]>=l2[0]となったら自動

def merge_sort(l, k):
    if len(l)<=1:
        return
    x=[]
    #リストを前半後半でわける
    for i in range(len(l)//2):
        x.append(l.pop(0))
    #それぞれ再帰的にmerge sort
    merge_sort(x, k)
    merge_sort(l, k)
    merge(l, x, k)

list1=[["A", 1, 1], ["B", 7, 2], ["C", 5, 3], ["D", 3, 3], ["E", 9, 2], 
["F", 2, 1], ["G", 4, 1], ["H", 6, 2], ["I", 8, 2], ["J", 10, 1]]
merge_sort(list1, 1)
print(list1)
merge_sort(list1, 2)
print(list1)

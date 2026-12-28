def num_to_words(mat):
    '''Converts a matrix of integers to a matrix of numbers in a csv file named words.csv'''
    D={0:'zero',1:'one',2:'two',3:'three',4:'four',5:'five',6:'six',7:'seven',8:'eight',9:'nine',10:'ten'}
    f=open('words.csv','w')
    n=len(mat)
    for i in range(n):
        for j in range(n):
            f.write(D[mat[i][j]])
            if j!=n-1:
                f.write(',')
        if i!=n-1:
            f.write('\n')
    f.close()

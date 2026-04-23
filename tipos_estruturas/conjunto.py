#conjunto

conjunto_a = {1,2,3,4}
conjunto_b = {3,4,5,6}

#união (juntar os dois conjuntos)

união = conjunto_a | conjunto_b
print(união) # {1,2,3,4,5,6}

#intersecção (juntar elementos em comum)
inter = conjunto_a & conjunto_b 
print(inter) # {3,4}

# diferença (elementos que estão no conjunto_a, mas não no conjunto_b)
difer = conjunto_a - conjunto_b
print(difer) # {1,2}

# diferença simétrica (elementos que estão em ambos, não são exibidos)
difer_sim = conjunto_a ^ conjunto_b
print(difer_sim)
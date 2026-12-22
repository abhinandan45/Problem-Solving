sen = """my name is Abhinandan sendhav i am AI ML developer. I am working on AI and ML projects. I am learning AI and ML 
concepts. I am exploring AI and ML applications."""


sp = sen.split()

freq = {}


for  i in sp:
    if i not in freq:
        freq[i] = 1

    else:
        freq[i] += 1

print(freq)
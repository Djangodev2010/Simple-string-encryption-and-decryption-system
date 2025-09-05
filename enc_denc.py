import random

# base string 
a = 'hello'

# list of all the encription dictionaries
b = [
    {
        'h': 'bw1',
        'e': 'u2h',
        'l': 'i28',
        'o': 'jx2'
    },
    
    {
        'h': 'n1',
        'e': 'fi',
        'l': '9x',
        'o': 'u2'
    }
]

""" creating a list to store the indexs of all
encryption dictionaries"""
enc_modes = [i for i in range(0, len(b))]

# selecting a random dictionary to encrypt 
enc_mode = random.randint(0, (len(b) - 1))

# encrypted string
c = ''

# the logic to encrypt the string
for i in range(0, len(enc_modes)):
    
    """checking if the encryption used is in        the dict"""
    if enc_mode == enc_modes[i]:
        for j in range(len(a)):
            
            """storing the current base str                        character inside a var to be used                  later"""
            d = a[j]
            
            """using the var d to build the new                 string"""
            c += b[i][d]

"""storing the new str and its encription dict id in a tuple"""
e = (c, enc_mode)

"""the length of each chunk of the new str(e.g., in 'hi',  'h': 'j38', 'i': 'i2x', where the chunk len is 3)"""
chunk_len = 0

# the dict to store the reverse of the enc dict
f = {}

# decrypted str
g = ''

# decryption logic
for i in range(0, len(enc_modes)):
    if e[1] == i:
        f = {k: v for v, k in b[i].items()}
        chunk_len = len(b[i]['h'])

chunks = [e[0][i: i+chunk_len] for i in range(0, len(e[0]), chunk_len)]


for chunk in chunks:
    g += f[chunk]

print(a)
print(c)
print(e)
print(chunk_len)
print(f)
print(chunks)
print(g)
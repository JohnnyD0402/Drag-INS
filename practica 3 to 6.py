practica 3 to 6


INS PRACTICAL 3 
Aim: Write a program to implement the following Transposition Cipher Techniques:  
1. Rail Fence Cipher 
2. Simple Columnar Technique 
 
1. Rail Fence Cipher 
The Rail Fence Cipher is a transposition cipher in which the plaintext is written in a zig-zag 
pattern across a fixed number of horizontal lines called rails. After placing the characters 
diagonally across the rails, the cipher text is formed by reading the characters row by row. 
This cipher does not change the letters themselves but changes their positions, making the 
message unreadable without knowing the number of rails used. 
 
Code:  
msg = input("Enter message to encrypt: ").replace(" ", "") 
rails = int(input("Enter number of rails: ")) 
 
def railfence(msg, rails): 
    mat = [['' for j in range(len(msg))] for i in range(rails)] 
     
    row, check = 0, 0 
     
    for char_indx in range(len(msg)): 
        mat[row][char_indx] = msg[char_indx] 
        if check == 0: 
            row += 1 
            if row == rails: 
                check = 1 
                row -= 2 
        else: 
            row -= 1 
            if row < 0: 
                check = 0 
16 
 
                row = 1 
     
    ct = "" 
    for i in range(rails): 
        for j in range(len(msg)): 
            if mat[i][j] != '': 
                ct += mat[i][j]   
    return ct 
 
cipher_text = railfence(msg, rails) 
print("Cipher Text: ", cipher_text)


explaination:- Input → User enters a message (spaces removed) and number of rails.
- Function → railfence(msg, rails) performs encryption.
- Matrix → A grid is created with rows = rails, columns = message length.
- Control → Variables track current rail and direction (down/up).
- Zig‑zag placement → Characters are placed diagonally across rails.
- Cipher text → Read the matrix row‑by‑row to form encrypted output.
- Return → Function returns the cipher text.
- Output → Program prints the encrypted message.



2. Simple Columnar cipher 
The Simple Columnar Cipher is a transposition cipher in which the plaintext is written row
wise into a rectangular table based on the length of a chosen keyword. If necessary, extra 
characters (usually x) are added to fill empty cells. The keyword letters are then arranged in 
alphabetical order, and the cipher text is formed by reading the columns in this sorted-key 
order. This cipher does not change the letters themselves, but rearranges their positions, 
providing basic message security. 
 
Code: 
import math 
 
msg = input("Enter message too encrypt here: ").replace(" ","") 
keyword = input("Enter a word to be used as keyword : ") 
 
def gentab(msg,col): 
    row = math.ceil(len(msg)/col) 
    cell = (row*col) - len(msg) 
    msg += 'x' * cell 
    tab=[] 
    for i in range(0,len(msg),col): 
        tab.append(list(msg[i:i+col])) 
    return tab 
 
def columnar(pt,key): 
    ct = "" 
    keys = sorted(list(key)) 
    matrix = gentab(pt, len(key)) 
    res=[] 
 
    for i in range(len(key)): 
        colindex = key.index(keys[i]) 
        for row in matrix: 
20 
 
            ct += row[colindex] 
    return ct 
print(columnar(msg,keyword))



explaination
- Input → User enters a message (spaces removed) and a keyword.
- Matrix creation → Message is arranged into rows and columns (based on keyword length). Empty cells are filled with x.
- Encryption function → Sorts the keyword alphabetically to decide column order.
- Column reading → Characters are read column‑by‑column according to keyword order.
- Cipher text → Combined characters form the encrypted message.
- Output → Program prints the cipher text.





INS PRACTICAL 4 
 
Aim: Write a program to implement RSA. 
 
RSA(Rivest–Shamir–Adleman) is a public key encryption algorithm used for secure data 
communication. It uses two keys: a public key to encrypt the message and a private key to 
decrypt it. RSA works by using large prime numbers, making it easy to encrypt data but very 
difficult to break, ensuring security and confidentiality. 
 
Code: 
import random, math 
 
msg = input("Enter the message to encrypt : ").replace(" ","") 
 
def gen_primes(n1, n2): 
    primes = [] 
    for i in range(n1, n2+1): 
        if i < 2: 
            continue 
        for j in range(2, i): 
            if(i%j == 0): 
                break 
        else: 
            primes.append(i) 
    return primes 
 
def gen_PU_PR_keys(): 
    p = random.choice(gen_primes(100, 200)) 
    q = random.choice(gen_primes(200, 300)) 
    n = p * q 
    phi = (p-1) * (q-1) 
23 
 
    #1<e<phi 
    e = 2 
    while(e < phi): 
        if math.gcd(e, phi) == 1: 
            break 
        else: 
            e += 1 
     
    i = 1 
    while True: 
        d = ((phi*i) + 1)/e 
         
        if int(d) == d: 
            break 
         
        else: 
            i += 1 
     
    return [e,d,n] 
 
def RSAencrypt(e, n, msg): 
    codes = [ord(i) for i in msg] 
    ct = [chr((pt**e) % n) for pt in codes] 
    return ct 
 
def RSAdecrypt(d, n, ct): 
    codes = [ord(i) for i in ct] 
    pt = [chr((ct**int(d)) % n) for ct in codes] 
    return pt 
 
24 
 
keys=gen_PU_PR_keys() 
e = keys[0] 
d = keys[1] 
n = keys[2] 
ct = RSAencrypt(e, n, msg) 
print(f"Cipher Text : ", ct) 
pt = RSAdecrypt(d, n, ct) 
print(f"Plain Text : ",''.join(pt))


ecplanation
- Import modules → random (for primes), math (for gcd).
- Input → User enters a message (spaces removed).
- Prime generation → Function finds primes in a given range.
- Key generation →
- Pick two primes p and q.
- Compute n = p*q.
- Compute phi = (p-1)*(q-1).
- Find public key e (coprime with phi).
- Find private key d using formula (k*phi+1)/e.
- Return [e, d, n].
- Encryption → Convert message to ASCII, apply (pt^e) mod n, convert back to characters.
- Decryption → Convert cipher to ASCII, apply (ct^d) mod n, convert back to characters.
- Keys → e = public, d = private, n = modulus.
- Output → Print cipher text and decrypted plain text.



INS PRACTICAL 5 
 
Aim: Write a program to implement the Diffie-Hellman key exchange 
 
Diffie–Hellman is a cryptographic key-exchange method that allows two parties to securely 
generate a common secret key over an insecure channel. 
• Public values: prime number p and primitive root q 
• Private keys: sender x, receiver y 
Formulas: 
• Sender public key:  R1 = (q^x) mod p 
• Receiver public key:  R2 = (q^y) mod p  
• Shared secret key: SK = (R2^x) mod p = (R1^y) mod p  
Both parties obtain the same secret key without sharing their private values. 
 
Code: 
p = int(input("Enter the prime number: ")) 
q = int(input("Enter the primitive root of the number: ")) 
x = int(input("Enter sender's random value: ")) 
y = int(input("Enter receiver's random value: ")) 
 
def sender_r1(p,q,x): 
    R1 = (q ** x) % p 
    return R1 
 
def sender_r2(p,q,y): 
    R2 = (q ** y) % p 
    return R2 
 
def gen_sender(r2,x): 
    sk = (r2 ** x) % p 
    return sk 
30 
 
def gen_receiver(r1,y): 
    sk = (r1 ** y) % p 
    return sk 
 
res1 = sender_r1(p,q,x) 
res2 = sender_r2(p,q,y) 
 
sk1 = gen_sender(res2, x) 
sk2 = gen_receiver(res1, y) 
 
if(sk1 == sk2): 
    print(f"The shared key: {sk1} ") 
else: 
    print(f"Unxepected Error")


explanation
 described:
- Inputs →
- p: large prime (public)
- q: primitive root of p (public)
- x: sender’s private random number
- y: receiver’s private random number
- Public values →
- Sender computes R1 = (q^x) mod p
- Receiver computes R2 = (q^y) mod p
- Shared secret key →
- Sender computes sk1 = (R2^x) mod p
- Receiver computes sk2 = (R1^y) mod p
- Verification →
- If sk1 == sk2, both sides share the same secret key.
- This proves the Diffie–Hellman exchange worked.
👉 In essence: Both sides use their private number + the other’s public value → they end up with the same shared secret key, without ever sending the private numbers.
Would you like me to also show a tiny numeric example (with small primes like p=23, q=5) so you can see how the math plays out step‑by‑step?





INS PRACTICAL 6 
 
Aim: Write a program to implement Keyloggers 
 
Keylogger is a program or device that records all keys pressed on a keyboard. It is used to 
monitor keyboard input, For learning and cybersecurity research, For parental or employee 
monitoring (with permission), To detect security threats and test system security. If used 
without consent, keyloggers are illegal and unethical. 
 
Code: 
pip install pynput 
Output: 
 
 
Code: 
from pynput.keyboard import Key, Listener 
def keypress(key): 
    print("Key pressed: ", key) 
def keyrelease(key): 
    if key == Key.esc: 
        return False 
with Listener(on_press = keypress, on_release = keyrelease) as lst: 
    lst.join()


    explanation
    - You install the pynput library to monitor keyboard input.
- Import Key (for special keys like Esc) and Listener (to listen for events).
- Define a function that runs when a key is pressed → it prints the key.
- Define another function that runs when a key is released → if Esc is released, the program stops.
- Start the listener → it keeps running, capturing key presses and releases, until Esc is pressed.

import string

def cheq_passtrength(password):
    strength = 0

    if len(password) >=8:
        strength +=1

    if any(c.islower() for c in password):
        strength +=1
    
    if any(c.isupper() for c in password):
        strength +=1
    
    if any(c.isdigit() for c in password):
        strength +=1

    if any(c in string.punctuation for c in password):
        strength +=1

    if strength <=2:
        return "Weak"

    else if strength <=4:
        return "Medium"

    else:
        return "Strong"

password = input("Masukan password: ")
result = cheq_passtrength(password)

print("Srength: ", result)
        

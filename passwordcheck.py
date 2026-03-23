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
        

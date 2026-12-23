def validate_pH(raw_pH: str) -> float:  
    try: #intake user's pH value from the get_desired_pH() function
        pH_value = float(raw_pH) #convert to float 
    except ValueError: #fail case: user entered a string
        raise ValueError("Please enter a numeric value!") 
    if not 0 <= pH_value <= 14: #fail case: pH scale only goes from 0 to 14
        raise ValueError("Please enter a pH between 0 and 14!")
    return pH_value #return pH value if valid, if not, send back to "try:"

def validate_pKa(raw_pKa: str) -> float:  
    """Validates the pKa value entered by the user."""
    try: #intake user's value from the get_desired_pKa() function
        pKa_value = float(raw_pKa)
    except ValueError: #fail case: user entered a string
        raise ValueError("Please enter a numeric value!")
    if pKa_value < 0: #fail case: user entered (-) pKa which requires different calculations 
        raise ValueError("A negative pKa for a conjugate acid-base pair " 
            "requires a non-aqueous solvent. The Henderson-Hasselbalch equation " 
            "is altered in this case, and out of the scope of this calculator."
            )
    return pKa_value #return pKa value if valid, if not, send back to "try:"
        
def validate_number(raw_number: str, name: str = "Value") -> float:
    """Convert text to a finite number greater than 0, or raise ValueError."""
    try: #intake user's number from following functions: vol, molarity, and mass
        number = float(raw_number) #convert into float
    except ValueError: #fail case: user entered a string
        raise ValueError(f"{name} must be a number!") #tell user to enter a number
    if not 0 < number < float("inf"): #volumes, molarities, masses cannot be (-) or 0
        raise ValueError(f"{name} must be greater than 0!") #tell user to enter a (+) number
    return number #return number if valid, if not, send back to "try:"

def validate_text(text:str) -> str:
    """Validates that the input text is not empty."""
    if not text.strip(): #normalize text
        raise ValueError("Please enter your answer") #fail case: user entered an empty string
    return text.strip() #return text if valid 


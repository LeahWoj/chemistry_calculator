#-----FUNCTIONS-----
    
def introduction(): 
    """Tells the user what the script calculates, what it will need, and how to enter info"""
    print("This script calculates the grams of reagents needed for a buffer solution at a " \
    "specific pH and volume using the pKa of the conjugate acid-base pair.")
    print("Please input quantities in the specified units.") #beg user to use specified units
    
#--VALIDATOR FUNCTIONS--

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

#--INPUT FUNCTIONS--

def get_acid_name() -> str:
    """Prompt user to enter the name of the HA of the buffer solution."""
    while True:
        raw_acid_name = input("Enter the name of the acid component: ") #intake user's input
        try: #pass through validator
            return validate_text(raw_acid_name) #return if valid
        except ValueError as e: #fail case: print error message
            print(e)
            
def get_base_name() -> str:
    """Prompt user to enter the name of the A- of the buffer solution."""
    while True: #intake user's input
        raw_base_name = input("Enter the name of the base component: ")
        try: #pass through validator
            return validate_text(raw_base_name)
        except ValueError as e: #fail case: print error message
            print(e)
            
def get_acid_molar_mass() -> float:
    """Prompts for the molar mass of the acid component in g/mol."""
    while True: #intake user's input
        raw_mass = input("Enter the molar mass of the acid component (in g/mol): ")
        try: #pass through validator
            return validate_number(raw_mass, "Molar mass")
        except ValueError as e: #fail case: print error message
            print(e)

def get_base_molar_mass() -> float:
    """Prompts for the molar mass of the base component in g/mol."""
    while True:
        raw_mass = input("Enter the molar mass of the base component (in g/mol): ")
        try: #pass through validator
            return validate_number(raw_mass, "Molar mass") 
        except ValueError as e: #fail case: print error message
            print(e)

def get_desired_pH() -> float:
    """Prompts the user to enter the desired pH of the buffer solution."""
    while True:
        raw_pH = input("Enter the desired pH of your buffer solution: ")
        try: #pass through validator
            return validate_pH(raw_pH)
        except ValueError as e: #fail fase: print error message
            print(e)
    
def get_desired_pKa() -> float:
    """Prompts the user to enter the pKa of the conjugate acid-base pair."""
    while True:
        raw_pKa = input("Enter the pKa of the conjugate acid-base pair: ")
        try: #pass through validator
            pKa_value = validate_pKa(raw_pKa)
        except ValueError as e:
            print(e)
            continue
        warning = pKa_warning(pKa_value) #check if user meant to enter dissimilar pKa and pH
        if warning: #if warning present, ask for confirmation
            print(warning)
        return pKa_value
    
def get_desired_volume() -> float:
    """Prompts for the desired volume in mL and returns it in liters."""
    while True: #intake user's input
        raw_volume = input("Enter the desired volume of your buffer solution (in mL): ")
        try: #pass through validator
            volume_ml = validate_number(raw_volume, "Volume")
        except ValueError as e: #fail case: print error message
            print(e)
            continue
        volume_l = volume_ml / 1000
        print(f"Your desired volume is {volume_l} liters") #for larger vol, liter may be more convenient
        return volume_l
    
def get_desired_molarity() -> float:
    """Prompts for the desired molarity in M"""
    while True: #intake user's input
        raw_molarity = input("Enter the desired molarity of your buffer solution (in M): ")
        try:
            molarity = validate_number(raw_molarity, "Molarity")
        except ValueError as e: #fail case: print error message
            print(e)
            continue
        print(f"Your desired molarity is {molarity} ")
        return molarity
    
#--WARNING FUNCTIONS--

def pKa_warning(value: float) -> str | None:
    """Issues a warning if the pKa value is outside the common range for buffers."""
    if value > 14:
        return("Although pKas above 14 are possible, they are less common in buffers. Please proceed with caution.")
    return None

def pKa_too_far_from_pH(desired_pH: float, pKa: float) -> str | None:
    """Issues a warning if the desired pH is too far from the pKa."""
    if abs(desired_pH - pKa) > 2: #pH is a logarithmic scale; differences of 2 units are significant
        return ("The desired pH is more than 2 units away from the pKa. "
                "This may result in a less effective buffer!")
    return None #keep it moving (in main())

#--CALCULATION FUNCTIONS--
def calculate_total_moles(volume_l: float, molarity: float) -> float:
    """Total moles of buffer components (acid + base)."""
    total_moles = volume_l * molarity #in chem, moles = vol * concentration
    return total_moles


def calculate_base_fraction(desired_pH: float, pKa: float) -> float:
    """Fraction of the buffer present as the base (A-)."""
    ratio = 10 ** (desired_pH - pKa)  #rearranged Henderson-Hasselbalch equation gives [A-]/[HA] ratio
    base_frac = ratio / (1 + ratio) #gives the fraction of the buffer present as the base
    return base_frac


def calculate_mass(fraction: float, total_moles: float, molar_mass: float) -> float:
    """Mass in grams of one component, given its fraction of the total."""
    grams_needed = fraction * total_moles * molar_mass #converts frac -> moles -> grams 
    return grams_needed

def format_percentages(base_frac: float, acid_frac: float) -> str:
    """Returns a sentence describing the acid/base composition."""
    return (f"The base makes up {base_frac * 100:.2f}% of the buffer, "
            f"and the acid makes up {acid_frac * 100:.2f}% of the buffer!")

#--PRINT FUNCTION--
def format_buffer_info(
    desired_volume_l: float,
    molarity: float,
    desired_pH: float,
    acid_name: str,
    base_name: str,
    acid_grams: float,
    base_grams: float,
) -> str:
    """Returns the final buffer preparation instructions."""
    return (
        f"To create {desired_volume_l * 1000:g} mL of a {molarity} M, "
        f"pH {desired_pH} buffer of {acid_name} and {base_name}:\n"
        f"Combine {acid_grams:.4f} g of {acid_name} with "
        f"{base_grams:.4f} g of {base_name}, dissolve in less than the "
        f"final volume of water, adjust using the appropriate " \
        f"counter ion, then dilute to {desired_volume_l * 1000:g} mL."
    )
    
#--MAIN FUNCTION--

def main():
    introduction()
    while True:
        desired_pH = get_desired_pH()
        pKa = get_desired_pKa()
#after assign pH and pKa,check if pKa and pH are too dissimilar 
#using the warning function. If yes, allow user to choose
#if they would like to continue on or restart
        warning = pKa_too_far_from_pH(desired_pH, pKa)
        if warning: #positive case - values are too dissimilar
            print(warning)
            choice = input("Continue anyway or restart? Type r to restart or  hit enter to continue: ").strip().lower()
            if choice in ("r", "restart", "n", "no"):
                continue  # re-enter pH and pKa
        break  # negative case - values accepted. Break out of while loop.

    acid_name = get_acid_name()
    acid_molar_mass = get_acid_molar_mass()
    base_name = get_base_name()
    base_molar_mass = get_base_molar_mass()
    desired_volume_l = get_desired_volume()
    molarity = get_desired_molarity()
    total_moles = calculate_total_moles(desired_volume_l, molarity)
    base_frac = calculate_base_fraction(desired_pH, pKa)
    acid_frac = 1 - base_frac #subtracts the base fraction from 1 to get the acid fraction
    base_grams = calculate_mass(base_frac, total_moles, base_molar_mass)
    acid_grams = calculate_mass(acid_frac, total_moles, acid_molar_mass)
    buffer_composition = format_percentages(base_frac, acid_frac)
    buffer_info = format_buffer_info(desired_volume_l, molarity, desired_pH,
        acid_name, base_name, acid_grams, base_grams)
    print()
    print(buffer_composition)
    print(buffer_info)

if __name__ == "__main__": #entry point for the script
    main()


#checklist: 
#should add some print function about dibasic / monobasic
#add a restart
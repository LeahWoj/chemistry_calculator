#---DEPENDENCIES---
#TO DO: import numpy as np, import matplotlib.pyplot as plt, import tkinter as tk in gui file
from calculators.validators import validate_pH #import validator for pH input/validation
from data import amino_acid_data #import the amino_acid_data module to access amino acid information
from data.amino_acid_data import AMINO_ACID_DATA #importing values from the amino_acid_data dict



#---VALIDATOR/GETTER FUNCTIONS---
#def get_float(
    #prompt, 
    #optional=False
    #):
    #while True:
        #try:
            #value = input(prompt).strip()
            #if optional and not value:
                #return None
            #pKas are allowed to be negative!   
            #return float(value)
        #except ValueError: #user entered text or empty input
            #print("Invalid input. Please enter a valid number.")

#---AMINO ACID CLASS---
class AminoAcid: #class structure of the amino acid with acid-base properties and side chain information
    """Amino acid class with acid–base properties and side chain information.

    Attributes:
        name (str): Full name of the amino acid.
        one_letter (str): One-letter code of the amino acid.
        amino_pka (float): pKa of the amino group. (alpha-amino of free amino acid)
        carboxyl_pka (float): pKa of the carboxyl group. (alpha-carboxyl of free amino acid)
        side_chain_pka (float, optional): pKa of the side chain where applicable.
        side_chain_type (str, optional): Type of the side chain where applicable.
    """


    def __init__( #class constructor with parameters for the amino acid instance
        self,
        name,
        one_letter,
        amino_pka,
        carboxyl_pka,
        side_chain_pka=None,
        side_chain_type=None,
        reference_pi=None,
    ): #hehe, sad face emoji
        self.name = name #assigning the full name of the amino acid
        self.one_letter = one_letter #assigning the one-letter code of the amino acid
        self.amino_pka = amino_pka #assigning the pKa of the amino group
        self.carboxyl_pka = carboxyl_pka #assigning the pKa of the carboxyl group
        self.side_chain_pka = side_chain_pka #assigning the pKa of the side chain where applicable
        self.side_chain_type = side_chain_type #assigning the type of the side chain where applicable
        self.reference_pi = reference_pi #store supplied reference pI value if available
        

#TO DO: For a user generated amino acid instance:
#name = input("Enter the full name of the amino acid: ").strip().lower()
#one_letter = input("Enter the one-letter code of the amino acid: ").strip().upper()
#amino_pka = get_float("Enter the pKa of the amino group: ")
#carboxyl_pka = get_float("Enter the pKa of the carboxyl group: ")
#side_chain_pka = get_float(
    #"Enter the side-chain pKa of the amino acid, or leave blank if none: ", 
    #optional=True
    #)
# Prompt the user for the side chain pKa and type, if applicable
#side_chain_type = None #set to None by default, not acidic/basic
#if side_chain_pka is not None: #if the user entered a side chain pKa, classify it
    #while True:
        #side_chain_type = input(
            #"Enter the type of the side chain (acidic/basic): "
            #).strip().lower()
        #if side_chain_type in ["acidic", "basic"]:
            #break #pass through
        #print("Invalid input. Please enter 'acidic' or 'basic'.") #try again




#amino_acid_instance = AminoAcid(
    #name=name,
    #one_letter=one_letter,
    #amino_pka=amino_pka,
    #carboxyl_pka=carboxyl_pka,
    #side_chain_pka=side_chain_pka,
    #side_chain_type=side_chain_type,
    #reference_pi=None,
#)

#---CORE LOGIC---

def get_desired_pH() -> float: #TO DO: move to GUI, replace input with GUI element for pH selection
    """Prompts the user to enter the pH of the buffer solution."""
    while True:
        raw_pH = input("Enter the pH of your buffer solution: ")
        try: #pass through validator
            return validate_pH(raw_pH)
        except ValueError as e: #fail case: print error message
            print(e)
def get_desired_amino_acid() -> AminoAcid:
    """Prompts user to select an amino acid"""
    while True:
        raw_amino_acid = input("Enter the one-letter code of the desired amino acid: ").strip().upper()
        
        if raw_amino_acid not in AMINO_ACID_DATA:
            print("Invalid amino acid code. Please enter a valid one-letter code.")
            continue
        
        amino_data = AMINO_ACID_DATA[raw_amino_acid] #local variable
        return AminoAcid(
            one_letter=raw_amino_acid,
            **amino_data
            ) #object creation


    
    
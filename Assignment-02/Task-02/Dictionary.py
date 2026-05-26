dict = {"hello": "world", "python": "programming", "tips": "assignment", 1 : "integer", 2: "float", 3: "boolean"}
print(dict.keys())      # Prints the keys of the dictionary
print(dict.values())    # Prints the values of the dictionary   
print(dict.items())    # Prints the key-value pairs of the dictionary
print(dict.items())    # Prints the key-value pairs of the dictionary

print(type(dict))



def invert_dict(input :dict[any, any]) -> dict[any, any]:

    '''
    This function takes a dictionary as input and returns a new dictionary with the keys and values inverted.
    Args:
        input (dict): A dictionary to be 
    Returns: 
        dict: A new dictionary with keys and values inverted.
     Raises:
        ValueError: If the input is not a dictionary.
    '''

    for key,value in input.items():
        input.update({value: key})
    return input  
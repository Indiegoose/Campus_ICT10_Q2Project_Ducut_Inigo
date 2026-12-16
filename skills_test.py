from pyscript import document

elements = {
    "H": ("Hydrogen", 1, "Nonmetal"),
    "HE": ("Helium", 2, "Noble Gas"),
    "C": ("Carbon", 6, "Nonmetal"),
    "N": ("Nitrogen", 7, "Nonmetal"),
    "O": ("Oxygen", 8, "Nonmetal"),
    "NA": ("Sodium", 11, "Alkali Metal"),
    "MG": ("Magnesium", 12, "Alkaline Earth Metal"),
    "CL": ("Chlorine", 17, "Halogen"),
    "K": ("Potassium", 19, "Alkali Metal"),
    "CA": ("Calcium", 20, "Alkaline Earth Metal"),
    "FE": ("Iron", 26, "Transition Metal"),
    "CU": ("Copper", 29, "Transition Metal"),
    "AG": ("Silver", 47, "Transition Metal"),
    "AU": ("Gold", 79, "Transition Metal")
}

def check_element(e):
    symbol = document.getElementById("symbol_input").value.strip().upper()
    output = document.getElementById("output")

    if symbol == "":
        output.innerHTML = "<span class='text-warning fw-bold'>Please enter a symbol first.</span>"
    elif symbol in elements:
        name, atomic_num, category = elements.get(symbol)
        output.innerHTML = f"""
            <h4 style='color: #d63384; font-weight: bold;'>{name} ({symbol})</h4>
            <p><b>Atomic Number:</b> {atomic_num}</p>
            <p><b>Classification:</b> {category}</p>
        """
    else:
        output.innerHTML = f"<span class='text-danger fw-bold'>{symbol} is not in the dictionary!</span>"
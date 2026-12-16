from pyscript import document

grade7 = {"Iwannago Home", "Iaintchoslav Reyes"}
grade8 = {"Ash Trevino", "Luisito Balajadia"}
grade9 = {"Shannon Debussy", "Jojo Siwa"}
grade10 = {"Venice Sibug", "Mikaella Genove"}

all_members = grade7 | grade8 | grade9 | grade10

def show_members():
    total = len(all_members)
    names = ", ".join(all_members)
    document.getElementById("output").innerHTML = f"""
        <p><b>All Members:</b> {names}</p>
        <p><b>Total Members:</b> {total}</p>
    """

def add_member(e):
    first = document.getElementById("fname").value.strip()
    last = document.getElementById("lname").value.strip()
    msg = document.getElementById("msg")
    full_name = f"{first} {last}".strip()

    if full_name != "":
        if full_name in all_members:
            msg.innerHTML = f"<span class='text-warning'>{full_name} is already in the set!</span>"
        else:
            new_member = {full_name}
            all_members.update(new_member)
            document.getElementById("fname").value = ""
            document.getElementById("lname").value = ""
            msg.innerHTML = f"<span class='text-success'>{full_name} added!</span>"
            show_members()
    else:
        msg.innerHTML = "<span class='text-warning'>Please enter a valid name.</span>"

show_members()
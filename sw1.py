from pyscript import document, display

my_list = ["Cassandra Mallari", "Madeline Narcisco", "Denie Manuntag", "Jiuliano Rivera"]

def show_list():
    output = document.getElementById("output")
    output.innerHTML = ""
    for item in my_list:
        display(item, target="output")

def get_full_name():
    f_name = document.getElementById("fname_input").value.strip()
    l_name = document.getElementById("lname_input").value.strip()
    return f"{f_name} {l_name}".strip()

def clear_inputs():
    document.getElementById("fname_input").value = ""
    document.getElementById("lname_input").value = ""

def append_value(e):
    full_name = get_full_name()
    message = document.getElementById("message")

    if full_name != "":
        if full_name in my_list:
            message.innerHTML = f"<span class='text-warning'>{full_name} is already in the list.</span>"
        else:
            my_list.append(full_name)
            message.innerHTML = f"<span class='text-success'>Congratulations {full_name}! You are now part of the Communication Arts Club.</span>"
            show_list()
            clear_inputs()
    else:
        message.innerHTML = "<span class='text-warning'>Please enter a valid name.</span>"

def remove_value(e):
    full_name = get_full_name()
    message = document.getElementById("message")

    if full_name in my_list:
        my_list.remove(full_name)
        message.innerHTML = f"<span class='text-danger'>{full_name} removed from the list.</span>"
        show_list()
        clear_inputs()
    else:
        message.innerHTML = f"<span class='text-warning'>{full_name} is not in the member list.</span>"

show_list()
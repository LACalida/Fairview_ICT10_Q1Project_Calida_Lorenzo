from pyscript import document, when

#order form validation and summary

@when("click", "#gng")
def place_order(event):
    name = document.querySelector("#name").value.strip()
    address = document.querySelector("#add").value.strip()
    contact = document.querySelector("#contact").value.strip()

    if not name or not address or not contact:
        message = "⚠️ Please fill out all fields before placing an order."
    elif not contact.isdigit() or not (10 <= len(contact) <= 11):
        message = "⚠️ Please enter a valid contact number (10 or 11 digits, numbers only)."
    else:
        selected = []
       if document.querySelector("#prod1").checked:
            selected.append("Rizal Burger")
        if document.querySelector("#prod2").checked:
            selected.append("Bonifacio Burger")
        if document.querySelector("#prod3").checked:
            selected.append("Aguinaldo Burger")
    if selected:
            message = (
                f"<b>Order Summary</b><br>"
                f"Name: {name}<br>"
                f"Address: {address}<br>"
                f"Contact: {contact}<br>"
                f"Order: {', '.join(selected)}<br><br>"
                f"Thank you for ordering at Manila's Hero Burgers! Expect your delivery <b>never.</b>"
            )
        else:
            message = f"Hi {name}, you didn’t pick any burgers. Please select at least one to place an order."


    document.querySelector("#output").innerHTML = message

#contact form thank you message

@when("click", "#sendBtn")
def show_thankyou(event):
    name = document.querySelector("#contact_name").value.strip()
    if not name:
        name = "there"
    message = f"Hi <b>{name}</b>! Thank you for reaching us. We have received your comment."
    document.querySelector("#thankyouMsg").innerHTML = message

# hi miss im so sorry ts is so messy i tried my best to make it work but i couldnt figure it out at first so then i looked at the stuff from w3schools miss and yeahhh i hope its okay miss sorryyyyyy my bad miss :pray:

import re
from datetime import datetime


BUSINESS_HOURS = {
    "monday": "9:00 AM - 6:00 PM",
    "tuesday": "9:00 AM - 6:00 PM",
    "wednesday": "9:00 AM - 6:00 PM",
    "thursday": "9:00 AM - 6:00 PM",
    "friday": "9:00 AM - 6:00 PM",
    "saturday": "10:00 AM - 2:00 PM",
    "sunday": "Closed"
}

PRODUCT_FAQS = {
    "price": "Our product prices depend on the selected model.",
    "delivery": "Standard delivery usually takes 3-5 business days.",
    "return": "Products can be returned within 7 days of delivery.",
    "payment": "We accept cash, cards, and online payments.",
    "warranty": "Our products come with a one-year warranty."
}


def get_business_hours():
    today = datetime.now().strftime("%A").lower()
    hours = BUSINESS_HOURS[today]
    return f"Business hours today ({today.title()}): {hours}"


def get_response(user_message):
    message = user_message.lower().strip()

    if re.search(r"\b(hi|hello|hey)\b", message):
        return "Hello! Welcome to our interactive assistant. How can I help you?"

    if re.search(r"\b(hours|timing|open|closed)\b", message):
        return get_business_hours()

    if re.search(r"\b(price|cost)\b", message):
        return PRODUCT_FAQS["price"]

    if re.search(r"\b(delivery|shipping)\b", message):
        return PRODUCT_FAQS["delivery"]

    if re.search(r"\b(return|refund)\b", message):
        return PRODUCT_FAQS["return"]

    if re.search(r"\b(payment|pay)\b", message):
        return PRODUCT_FAQS["payment"]

    if re.search(r"\b(warranty|guarantee)\b", message):
        return PRODUCT_FAQS["warranty"]

    if re.search(r"\b(thank|thanks)\b", message):
        return "You're welcome! Happy to help."

    if re.search(r"\b(bye|goodbye)\b", message):
        return "Goodbye! Have a wonderful day."

    return (
        "Sorry, I didn't understand that. "
        "Please ask about product price, delivery, returns, "
        "payment, warranty, or business hours."
    )


def main():
    print("=" * 55)
    print("       RULE-BASED INTERACTIVE TERMINAL ASSISTANT")
    print("=" * 55)
    print("Assistant: Hello! How can I help you today?")
    print("Type 'bye', 'exit', or 'quit' to end the conversation.")

    while True:
        user_message = input("\nYou: ").strip()

        if not user_message:
            print("Assistant: Please enter a message.")
            continue

        if re.fullmatch(r"(bye|goodbye|exit|quit)", user_message, re.IGNORECASE):
            print("Assistant: Goodbye! Have a wonderful day.")
            break

        response = get_response(user_message)
        print("Assistant:", response)


if __name__ == "__main__":
    main()

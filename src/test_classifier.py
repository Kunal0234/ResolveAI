from src.classifier import classify_ticket

tickets = [
    "I paid for my subscription but my account still shows the free plan.",

    "The application crashes every time I click the login button.",

    "My order was supposed to arrive yesterday but it has not been delivered.",

    "I cannot reset my password because I am not receiving the OTP.",

    "I was charged twice for the same subscription."
]

for index, ticket in enumerate(tickets, start=1):

    print(f"\nTicket {index}: {ticket}")

    result = classify_ticket(ticket, provider="gemini")

    print("Classification:", result)
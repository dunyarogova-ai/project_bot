#Авдотья
def format_money(amount):
    return f"{amount:,}".replace(",", " ") + " ₽"

def parse_amount(text):
    try:
        amount = int(text)

        if not 0 < amount <= 1000000000:
            return None

        return amount

    except ValueError:
        return None

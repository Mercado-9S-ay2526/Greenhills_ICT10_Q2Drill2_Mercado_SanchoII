#Candidate Verification System<
from pyscript import document

club_members = [
    "Josua Ortiz",
    "Sancho II",
    "El Chapulin",
    "Darren Wattkins Jr.",
    "Bartholomew Saquan",
]


def check_candidate(e):
    FIRST_NAME = document.getElementById("FIRST-NAME").value.strip()
    LAST_NAME= document.getElementById("LAST-NAME").value.strip()
    FULL_NAME = f"{FIRST_NAME} {LAST_NAME}".strip()

    MEMBER_NAMES = [name.casefold() for name in club_members]
    is_member = FULL_NAME.casefold() in MEMBER_NAMES

    messages = {
        True: f"Congratulations {FULL_NAME}! You are now part of the ICT club.",
        False: f"Sorry {FULL_NAME}, your name is not on the list.",
    }

    document.getElementById("result").textContent = messages[is_member]
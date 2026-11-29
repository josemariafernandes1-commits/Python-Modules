from pydantic import BaseModel, ValidationError, Field, model_validator
from datetime import datetime
from enum import Enum


class ContactType(str, Enum):
    RADIO = "radio"
    VISUAL = "visual"
    PHYSICAL = "physical"
    TELEPATHIC = "telepathic"


class AlienContact(BaseModel):
    contact_id: str = Field(min_length=5, max_length=15)
    timestamp: datetime
    location: str = Field(min_length=3, max_length=100)
    contact_type: ContactType
    signal_strength: float = Field(ge=0.0, le=10.0)
    duration_minutes: int = Field(ge=1, le=1440)  # Max: 24 hours
    witness_count: int = Field(ge=1, le=100)
    message_received: str | None = Field(default=None, max_length=500)
    is_verified: bool = False

    @model_validator(mode="after")
    def confirm_contact(self) -> "AlienContact":
        errors = []
        if not self.contact_id.startswith("AC"):
            errors.append("Contact ID must start with 'AC'")
        if self.contact_type == ContactType.PHYSICAL and not self.is_verified:
            errors.append("Physical contact reports must be verified")
        if (self.contact_type == ContactType.TELEPATHIC
           and self.witness_count < 3):
            errors.append("Telepathic contact requires at least 3 witnesses")
        if self.signal_strength > 7.0 and self.message_received is None:
            errors.append("Strong signals (> 7.0) should include "
                          "received messages")
        if errors:
            raise ValueError("\n".join(errors))
        return self


def test_report(contact: AlienContact) -> None:
    print("========================================")
    print("Valid contact report:")
    print(f"ID: {contact.contact_id}")
    print(f"Type: {contact.contact_type.value}")
    # print(f"Date of Contact: "
    #       f"{contact.timestamp.strftime('%d/%m/%Y %H:%M')}")
    print(f"Location: {contact.location}")
    print(f"Signal: {contact.signal_strength}/10")
    print(f"Duration: {contact.duration_minutes} minutes")
    print(f"Witnesses: {contact.witness_count}")
    message = ("None" if contact.message_received is None
               else contact.message_received)
    print(f"Message: {message!r}")
    # print(f"Message Verification: "
    #       f"{'Confirmed' if {contact.is_verified} else 'Not Confirmed'}")
    print()


def main() -> None:
    print("Alien Contact Log Validation")
    try:
        contact1 = AlienContact(contact_id="AC_2024_001",
                                timestamp=datetime(2026, 11, 26, 14, 23, 47),
                                location="Area 51, Nevada",
                                contact_type=ContactType.RADIO,
                                signal_strength=8.5,
                                duration_minutes=45,
                                witness_count=5,
                                message_received="Greetings from "
                                "Zeta Reticuli",
                                is_verified=True)
        test_report(contact1)
    except ValidationError as e:
        print("========================================")
        print("Expected validation error(s):")
        for error in e.errors():
            print(error["msg"].removeprefix("Value error, "))
    try:
        contact2 = AlienContact(contact_id="C_2024_001",
                                timestamp=datetime(2026, 11, 26, 14, 23, 47),
                                location="Area 51, Nevada",
                                contact_type=ContactType.TELEPATHIC,
                                signal_strength=8.5,
                                duration_minutes=45,
                                witness_count=2,
                                message_received="Greetings from "
                                "Zeta Reticuli",
                                is_verified=True)
        test_report(contact2)
    except ValidationError as e:
        print("========================================")
        print("Expected validation error(s):")
        for error in e.errors():
            print(error["msg"].removeprefix("Value error, "))


if __name__ == "__main__":
    main()

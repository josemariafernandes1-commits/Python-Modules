from pydantic import BaseModel, ValidationError, Field, model_validator
from datetime import datetime
from enum import Enum


class Rank(str, Enum):
    CADET = "cadet"
    OFFICER = "officer"
    LIEUTENANT = "lieutenant"
    CAPTAIN = "captain"
    COMMANDER = "commander"


class CrewMember(BaseModel):
    member_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=2, max_length=50)
    rank: Rank
    age: int = Field(ge=18, le=80)
    specialization: str = Field(min_length=3, max_length=30)
    years_experience: int = Field(ge=0, le=50)
    is_active: bool = True


class SpaceMission(BaseModel):
    mission_id: str = Field(min_length=5, max_length=15)
    mission_name: str = Field(min_length=3, max_length=100)
    destination: str = Field(min_length=3, max_length=50)
    launch_date: datetime
    duration_days: int = Field(ge=1, le=3650)  # max 10 years
    crew: list[CrewMember] = Field(min_length=1, max_length=12)
    mission_status: str = "planned"
    budget_millions: float = Field(ge=1.0, le=10000.0)  # million dollars

    @model_validator(mode="after")
    def confirm_mission(self) -> "SpaceMission":
        errors: list[str] = []
        if not self.mission_id.startswith("M"):
            errors.append("Mission ID must start with 'M'")
        if not any(member.rank in (Rank.COMMANDER, Rank.CAPTAIN)
           for member in self.crew):
            errors.append("Missions must have at least "
                          "one Commander or Captain")
        if (self.duration_days > 365 and
            sum(member.years_experience >= 5 for
                member in self.crew) * 2 < len(self.crew)):
            errors.append("For mission durations over one year, "
                          "crew compositions must reflect at least half "
                          "of members with 5+ "
                          "years of mission experience")
        if any(not member.is_active for member in self.crew):
            errors.append("All crew members must be on active duty")
        if errors:
            raise ValueError("\n".join(errors))
        return self


def test_report(mission: SpaceMission) -> None:
    print("========================================")
    print("Valid mission created:")
    print(f"Mission: {mission.mission_name}")
    print(f"ID: {mission.mission_id}")
    # print(f"Launch date: "
    #       f"{mission.launch_date.strftime('%d/%m/%Y %H:%M')}")
    print(f"Destination: {mission.destination}")
    print(f"Duration: {mission.duration_days} days")
    print(f"Budget: ${mission.budget_millions}M")
    print(f"Crew size: {len(mission.crew)}")
    print("Crew members:")
    for member in mission.crew:
        print(f"- {member.name} ({member.rank.value}) - "
              f"{member.specialization}")
    print()


def main() -> None:
    print("Space Mission Crew Validation")
    mission_crew1 = {
        "mission_id": "M2024_MARS",
        "mission_name": "Mars Colony Establishment",
        "destination": "Mars",
        "launch_date": datetime(2026, 11, 24, 17, 3, 23),
        "duration_days": 900,
        "crew": [
            {"member_id": "M243", "name": "Sarah Connor", "rank": "commander",
             "age": 37, "specialization": "Mission Command",
             "years_experience": 13,
             },
            {"member_id": "M510", "name": "John Smith", "rank": "lieutenant",
             "age": 28, "specialization": "Navigation", "years_experience": 6,
             },
            {"member_id": "M886", "name": "Alice Johnson", "rank": "officer",
             "age": 33, "specialization": "Engineering", "years_experience": 9,
             },
           ],
        "mission_status": "dispatched",
        "budget_millions": 2500.0
    }
    mission_crew2 = {
        "mission_id": "D2024_MARS",
        "mission_name": "Mars Colony Establishment",
        "destination": "Mars",
        "launch_date": datetime(2026, 11, 24, 17, 3, 23),
        "duration_days": 366,
        "crew": [
            {"member_id": "M243", "name": "Sarah Connor", "rank": "cadet",
             "age": 37, "specialization": "Mission Command",
             "years_experience": 12,
             },
            {"member_id": "M510", "name": "John Smith", "rank": "cadet",
             "age": 28, "specialization": "Navigation", "years_experience": 4,
             },
            {"member_id": "M886", "name": "Alice Johnson", "rank": "cadet",
             "age": 33, "specialization": "Engineering", "years_experience": 4,
             "is_active": False},
           ],
        "mission_status": "dispatched",
        "budget_millions": 2500.0
    }
    mission_crew3 = {
        "mission_id": "M2024_MARS",
        "mission_name": "Mars Colony Establishment",
        "destination": "Mars",
        "launch_date": datetime(2026, 11, 24, 17, 3, 23),
        "duration_days": 900,
        "crew": [
            {"member_id": "M243", "name": "Sarah Connor", "rank": "commander",
             "age": 37, "specialization": "Mission Command",
             "years_experience": 13,
             },
            {"member_id": "M510", "name": "John Smith", "rank": "lieutenant",
             "age": 16, "specialization": "Navigation", "years_experience": 6,
             },
            {"member_id": "M886", "name": "Alice Johnson", "rank": "officer",
             "age": 83, "specialization": "Engineering", "years_experience": 9,
             },
           ],
        "mission_status": "dispatched",
        "budget_millions": 2500.0
    }
    for id, mission_data in [("Mission 1", mission_crew1),
                             ("Mission 2", mission_crew2),
                             ("Mission 3", mission_crew3)]:
        try:
            mission = SpaceMission.model_validate(mission_data)
            test_report(mission)
        except ValidationError as e:
            print("========================================")
            print(f"For {id}: Expected validation error(s):")
            for error in e.errors():
                message = error["msg"].removeprefix("Value error, ")
                if error["loc"]:
                    location = ", ".join(str(bug) for bug in error["loc"])
                    print(f"{location}: {message}")
                else:
                    print(message)
            print()


if __name__ == "__main__":
    main()

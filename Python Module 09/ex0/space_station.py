from pydantic import BaseModel, ValidationError, Field
from datetime import datetime


class SpaceStation(BaseModel):
    station_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=1, max_length=50)
    crew_size: int = Field(ge=1, le=20)
    power_level: float = Field(ge=0.0, le=100.0)
    oxygen_level: float = Field(ge=0.0, le=100.0)
    last_maintenance: datetime
    is_operational: bool = True
    notes: str | None = Field(default=None, max_length=200)


def test_report(station: SpaceStation) -> None:
    print("========================================")
    print("Valid station created:")
    print(f"ID: {station.station_id}")
    print(f"Name: {station.name}")
    print(f"Crew: {station.crew_size} people")
    print(f"Power: {station.power_level}%")
    print(f"Oxygen: {station.oxygen_level}%")
    print(f"Status: {'Operational' if station.is_operational else
                     'Not Operational'}")
    # print(f"Last Maintenance Date: "
    #       f"{station.last_maintenance.strftime('%d/%m/%Y %H:%M')}")
    print()


def main() -> None:
    print("Space Station Data Validation")
    try:
        station1 = SpaceStation(station_id="ISS001",
                                name="International Space Station",
                                crew_size=6, power_level=85.5,
                                oxygen_level=92.3,
                                last_maintenance="2026-11-23T14:23:47",
                                is_operational=True,
                                notes="Keep the light on!")
        test_report(station1)
        station2 = SpaceStation(station_id="ISS001",
                                name="International Space Station",
                                crew_size=21, power_level=85.5,
                                oxygen_level=192.3,
                                last_maintenance="2026-11-23T14:23:47",
                                is_operational=True,
                                notes="Keep the light on!")
        test_report(station2)
    except ValidationError as e:
        print("========================================")
        print("Expected validation error(s):")
        for error in e.errors():
            print(f"{error['loc'][0]}: {error["msg"]}")


if __name__ == "__main__":
    main()

def main() -> None:
    print("=== Kaboom 0 ===")
    print("Using grimoire module directly")
    print("Testing record light spell: ", end="")
    from alchemy.grimoire import light_spell_record
    print(light_spell_record("Fantasy", "Earth, wind and fire"))


if __name__ == "__main__":
    main()

#Safira Wahyu Rosiana/25083010026
#Alya Aziza Khairunnisa/25083010069
#Naswa Azzahra/25083010134
#Nasyitha Latifa Zain/25083010142

def ask(question):
    while True:
        answer = input(question + " (yes/no): ").lower()
        if answer in ["yes", "no"]:
            return answer == "yes"
        else:
            print("Invalid input! Please answer 'yes' or 'no'.")

def expert_system():
    print("=== ENVIRONMENTAL PROBLEM IDENTIFICATION EXPERT SYSTEM ===\n")

    facts = {}

    # Environmental condition questions
    facts["smoke"] = ask("Is there thick smoke from vehicles or factories?")
    facts["air_odor"] = ask("Does the air have an unpleasant smell?")
    facts["respiratory_issues"] = ask("Do people often experience respiratory problems?")

    facts["water_turbid"] = ask("Does the river water look turbid?")
    facts["water_odor"] = ask("Does the water smell bad?")
    facts["dead_fish"] = ask("Are there dead fish in the river?")

    facts["soil_waste"] = ask("Is the soil filled with waste?")
    facts["chemical_waste"] = ask("Are there chemical substances or waste in the soil?")
    facts["infertile_soil"] = ask("Has the soil become infertile?")

    facts["illegal_logging"] = ask("Is there illegal logging?")
    facts["deforestation"] = ask("Does the forest look barren?")
    facts["habitat_loss"] = ask("Is wildlife habitat being disrupted?")

    facts["temperature_rise"] = ask("Is the air temperature increasing?")
    facts["melting_ice"] = ask("Is polar ice melting?")
    facts["extreme_weather"] = ask("Is the weather becoming unpredictable?")

    facts["heavy_rain"] = ask("Is there heavy rainfall?")
    facts["poor_drainage"] = ask("Is the drainage system poor?")
    facts["overflowing_water"] = ask("Does water often overflow?")

    facts["low_rainfall"] = ask("Is rainfall very low?")
    facts["dry_water_sources"] = ask("Are water sources drying up?")
    facts["cracked_soil"] = ask("Is the soil cracked?")

    facts["slope_area"] = ask("Is the area located on a slope?")
    facts["unstable_soil"] = ask("Is the soil unstable?")
    facts["continuous_rain"] = ask("Has it been raining continuously?")

    facts["high_density"] = ask("Is population density high?")
    facts["lack_green_space"] = ask("Is green space very limited?")
    facts["urban_pollution"] = ask("Is urban pollution high?")

    facts["marine_waste"] = ask("Is there waste in the sea?")
    facts["damaged_reef"] = ask("Are coral reefs damaged?")
    facts["declining_fish"] = ask("Is the fish population declining?")

    print("\n=== DIAGNOSIS RESULT ===")

    # Rule Base (IF-THEN)
    if facts["smoke"] and facts["air_odor"] and facts["respiratory_issues"]:
        print("- Air Pollution")

    if facts["water_turbid"] and facts["water_odor"] and facts["dead_fish"]:
        print("- Water Pollution")

    if facts["soil_waste"] and facts["chemical_waste"] and facts["infertile_soil"]:
        print("- Soil Pollution")

    if facts["illegal_logging"] and facts["deforestation"] and facts["habitat_loss"]:
        print("- Forest Degradation")

    if facts["temperature_rise"] and facts["melting_ice"] and facts["extreme_weather"]:
        print("- Global Warming")

    if facts["heavy_rain"] and facts["poor_drainage"] and facts["overflowing_water"]:
        print("- Flooding")

    if facts["low_rainfall"] and facts["dry_water_sources"] and facts["cracked_soil"]:
        print("- Drought")

    if facts["slope_area"] and facts["unstable_soil"] and facts["continuous_rain"]:
        print("- Landslide")

    if facts["high_density"] and facts["lack_green_space"] and facts["urban_pollution"]:
        print("- Decline in Urban Environmental Quality")

    if facts["marine_waste"] and facts["damaged_reef"] and facts["declining_fish"]:
        print("- Marine Ecosystem Damage")

    print("\n=== FINISHED ===")

# Run the expert system
expert_system()


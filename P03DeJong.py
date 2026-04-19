import constraint
from constraint import AllDifferentConstraint
problem = constraint.Problem()


positions = range(1, 7)
appname = ["Angry Ants", "Bubble Bombs", "Castle Crunch", "Flowcarts", "Peter Parka", "Vitalinks"]
developers = ["Apptastic", "BeGamez", "Digibits", "Novio", "Trebuchet", "Vortia"]
download_count = ["2.3", "4.2", "5.5", "6.8", "7.2", "8.9"]
months = ["March", "April", "May", "June", "July", "August"]

for category in [appname, developers, download_count, months]:
    problem.addVariables(category, positions)
    problem.addConstraint(AllDifferentConstraint(), category)

# Add the constaint where March comes before April comes before May etc.
problem.addConstraint(lambda mar, apr, may, jun, jul, aug: mar < apr and apr < may and may < jun and jun < jul and jul < aug, ("March", "April", "May", "June", "July", "August"))

# 1. The app with 6.8 million downloads was released 1 month earlier than the app released by Digibits.
problem.addConstraint(lambda a, b: a+1 == b, ("6.8", "Digibits"))

# 2. Of the app released by Apptastic and the app released by Novio, one was released in May and the other
#    has 4.2 million downloads.
problem.addConstraint(
    lambda apptastic, novio, may, d42: 
        (apptastic == may and novio == d42) ^ (novio == may and apptastic == d42), # xor operator: ^
    ("Apptastic", "Novio", "May", "4.2")
)

# 3. The app with 8.9 million downloads was released 2 months later than Vitalinks.
problem.addConstraint(lambda vitalinks, app: vitalinks + 2 == app, ("Vitalinks", "8.9"))

# 4. The six apps are Peter Parka, the game with 5.5 million downloads, the app released by Trebuchet, the
#    application with 6.8 million downloads, the app released in August and the app released by Apptastic.
problem.addConstraint(AllDifferentConstraint(), ["Peter Parka", "5.5", "Trebuchet", "6.8", "August", "Apptastic"])

# 5. The app released in May has 7.2 million downloads.
problem.addConstraint(lambda may, app: may == app, ("May", "7.2"))

# 6. Flowcarts was released 1 month earlier than the app with 4.2 million downloads.
problem.addConstraint(lambda flowcarts, app: flowcarts + 1 == app, ("Flowcarts", "4.2"))

# 7. The game with 5.5 million downloads was released 1 month earlier than Angry Ants.
problem.addConstraint(lambda app, angryants: app+1 == angryants, ("5.5", "Angry Ants"))

# 8. The application released in July was made by Novio.
problem.addConstraint(lambda novio, july: novio == july, ("Novio", "July"))

# 9. Bubble Bombs was released earlier than the game released by Vortia.
problem.addConstraint(lambda bubblebombs, vortia: bubblebombs < vortia, ("Bubble Bombs", "Vortia"))

solutions = problem.getSolutions()

# Print each full solution
for idx, solution in enumerate(solutions, start=1):
    print(f"\n🧩 Solution {idx}")
    # The range should be 1 to 6 (inclusive) for 6 positions
    for i in positions:
        name = next(k for k in appname if solution[k] == i)
        devs = next(k for k in developers if solution[k] == i)
        download = next(k for k in download_count if solution[k] == i)
        release = next(k for k in months if solution[k] == i)

        print(f"App {i}:")
        print(f"   Name: {name}")
        print(f"   Developer: {devs}")
        print(f"   Downloads: {download}")
        print(f"   Release: {release}")

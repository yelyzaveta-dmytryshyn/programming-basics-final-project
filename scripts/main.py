import subprocess
import sys

scripts = ["scripts/fetch_data.py", "scripts/load_data.py", "scripts/explore.py","scripts/questions.py", "scripts/plots.py"]
questions_script = "scripts/questions.py"
answers = "results/answers.txt"

#Run the scripts and write output from questions.py into answers.txt
with open(answers, "w") as f:
    for script in scripts:
        if script == questions_script:
            subprocess.run([sys.executable, script], stdout=f, stderr=subprocess.STDOUT)
            print("Answers are ready!")
        else:
            subprocess.run([sys.executable, script])

print("Successful run. Check results folder for outputs.")
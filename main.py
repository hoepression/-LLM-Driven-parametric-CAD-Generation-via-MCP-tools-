"""
main.py - Entry point for text-to-CadQuery prototype
"""
from cad_generator import prompt_to_cadquery
import sys

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python main.py <prompt>")
        print("Example: python main.py 'Create a hollow cylindrical spacer with outer diameter 40 mm, inner diameter 20 mm, and height 15 mm.'")
        sys.exit(1)
    prompt = sys.argv[1]
    cq_code = prompt_to_cadquery(prompt)
    with open("output.py", "w") as f:
        f.write(cq_code)
    print("CadQuery script written to output.py")

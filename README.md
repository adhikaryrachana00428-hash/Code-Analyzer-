**__ Code Intelligence Tool__**

**A static code analysis web tool that analyzes Python code and provides insights on:
	•	Time complexity estimation (rule-based)
	•	Code structure analysis
	•	Recursion detection
	•	Optimization suggestions

Built with Python (Flask) + AST parsing + modern frontend UI.

⸻

* What this project does

	Paste Python code into the editor → click analyze → get:
	 	Estimated Big-O complexity
	 	Code insights (loops, recursion, structure)
	 	Optimization suggestions
	 	[Clean developer-style report UI]

* How it runs *****

This is a local web application.

It does NOT run as a desktop app or file.

Instead:

    *** Python runs a local server
    *** Browser connects to it

⸻

* How to run the project

1. Install dependencies
        pip install flask

2. Go to project folder
        cd code-intelligence-tool

3. Run the backend server   
        python3 app.py

4. Open in browser
    After running, you will see:
        "Running on http://127.0.0.1:5000/"

    Open this in your browser:
        "http://127.0.0.1:5000/"


* Project Structure:

code-intelligence-tool/
│
├── app.py                 => (Flask backend server)
│
├── analyzer/               => (Core analysis engine)
│   ├── parser.py
│   ├── visitor.py
│   ├── complexity.py
│   ├── insight.py
│   ├── suggestion.py
│
├── templates/
│   └── index.html         => (Frontend UI)
│
├── static/
│   └── app.js              => (Frontend logic (API calls))
│
├── examples/              => (Sample Python inputs)
└── formatter/             => (Output formatting utilities)


* How it works (architecture):

User Code
   |

Frontend (HTML + JS)
   | [fetch("/analyze")]

Flask Backend (app.py)
   |

AST Parser + Rule Engine
   |

Insights + Complexity + Suggestions
   |

Frontend Dashboard UI

* Features

* Code Analysis
		Detects loops
		Detects nested loops
		Detects recursion

* Complexity Estimation
		O(1), O(n), O(n²), O(2^n) [** heuristic-based **]

* Suggestions Engine
		Recommends hashmap usage
		Suggests memoization for recursion
		Highlights inefficiencies


* UI Features
		Dark modern developer-style interface
		Card-based analysis dashboard
		VS Code-inspired layout
		** further betterment **

* Important Notes
		This runs locally only
		Uses Flask development server (not production-ready)
		Complexity estimation is heuristic-based, not exact compiler analysis

⸻

* Future Improvements
		Better UI/UX
		Provide hints to better code
		Line-by-line code highlighting
		Deploy online (Vercel + backend)
		AI-powered explanations
		Will try to add other languages as well


* Tech Stack
		HTML + CSS + JavaScript
		Python
		Flask
		AST (Abstract Syntax Tree)
		

⸻

* Author's note
	This project is done for my basic and better understanding of how python can be implemented in my websites, connecting backends, using of flask and very basic understanding of usage of AST.

* Run Summary:

pip install flask
python3 app.py
open http://127.0.0.1:5000/
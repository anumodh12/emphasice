from django.shortcuts import render
EVENTS=[
{"slug":"hackathon","name":"Hackathon","dept":"Computer Science","category":"Tech","entry":"₹200","prize":"₹25,000","description":"Build bold ideas into working prototypes. A high-energy challenge for makers, coders and problem-solvers.","symbol":"⌘","tag":"Build / Code / Create"},
{"slug":"coding","name":"Coding","dept":"Computer Science","category":"Tech","entry":"₹49","prize":"₹3,000","description":"Think fast, write clean and solve the challenge under pressure.","symbol":"{ }","tag":"Competitive programming"},
{"slug":"it-quiz","name":"IT Quiz","dept":"Computer Science","category":"Tech","entry":"—","prize":"₹3,000","description":"A battle of tech knowledge, logic and quick recall.","symbol":"⌁","tag":"Technology / Logic"},
{"slug":"web-design","name":"Web Design","dept":"Computer Science","category":"Tech","entry":"₹49","prize":"₹3,000","description":"Turn a blank canvas into a sharp digital experience.","symbol":"◫","tag":"Design / Frontend"},
{"slug":"debugging","name":"Debugging","dept":"Computer Science","category":"Tech","entry":"₹49","prize":"₹1,500","description":"Find the flaw. Fix the code. Beat the clock.","symbol":"⌘","tag":"Find / Fix / Finish"},
{"slug":"prompt-engineering","name":"Prompt Engineering","dept":"Computer Science","category":"Open","entry":"₹1,500","prize":"₹1,500","description":"Shape intelligence with precision. Make the prompt do more.","symbol":"✳","tag":"AI / Creativity"},
{"slug":"problem-solving","name":"Problem Solving & Idea Generation","dept":"Computer Science","category":"Open","entry":"—","prize":"₹1,500","description":"Bring sharp thinking and original ideas to the table.","symbol":"◇","tag":"Ideas / Innovation"},
{"slug":"guess-the-logo","name":"Guess the Logo","dept":"Computer Science","category":"Open","entry":"—","prize":"₹1,000","description":"Recognise the brands behind the symbols.","symbol":"◉","tag":"Visual challenge"},
{"slug":"chess","name":"Chess","dept":"Commerce","category":"Commerce","entry":"₹49","prize":"₹2,000","description":"A contest of strategy, patience and nerve.","symbol":"♞","tag":"Strategy / Board game"},
{"slug":"maze-puzzle","name":"Maze & Puzzle","dept":"Commerce","category":"Commerce","entry":"₹99","prize":"₹2,000","description":"Navigate the maze. Crack the puzzle.","symbol":"⌗","tag":"Logic / Puzzle"},
{"slug":"quiz","name":"Quiz","dept":"Commerce","category":"Commerce","entry":"₹49","prize":"₹1,500","description":"A fast-paced test of curiosity and knowledge.","symbol":"?","tag":"Knowledge / Teamwork"},
{"slug":"auction","name":"Auction Competition","dept":"Economics","category":"Economics","entry":"—","prize":"₹3,000","description":"Read the room, manage your budget and make the winning call.","symbol":"↗","tag":"Economics / Strategy"},
{"slug":"business-pitching","name":"Business Pitching","dept":"Economics","category":"Economics","entry":"—","prize":"₹3,000","description":"Pitch a powerful idea with clarity and commercial sense.","symbol":"✦","tag":"Entrepreneurship"},
{"slug":"debate","name":"Debate","dept":"History & Political Science","category":"Culture","entry":"₹49","prize":"₹2,000","description":"Make your case. Challenge the other side. Own the argument.","symbol":"✦","tag":"Public speaking"},
{"slug":"film-fest","name":"Film Fest","dept":"History & Political Science","category":"Culture","entry":"₹10","prize":"Exhibition","description":"A showcase of stories, perspectives and visual creativity.","symbol":"▶","tag":"Cinema / Exhibition"},
{"slug":"food-fest","name":"Food Fest","dept":"History & Political Science","category":"Culture","entry":"—","prize":"Festival","description":"Discover flavors, stalls and campus festival energy.","symbol":"✺","tag":"Food / Campus life"},
{"slug":"science-challenge","name":"LogicLab: Beyond the Chip","dept":"Science","category":"Science","entry":"Confirm","prize":"Prizes","description":"Explore the logic behind technology and push beyond the obvious.","symbol":"⌬","tag":"Science / Logic"},
{"slug":"unmasking-enigma","name":"Unmasking Enigma","dept":"Science","category":"Science","entry":"Confirm","prize":"Prizes","description":"Decode clues, connect patterns and reveal the answer.","symbol":"◈","tag":"Mystery / Reasoning"},
{"slug":"cube-rush","name":"Cube Rush","dept":"Science","category":"Science","entry":"Confirm","prize":"Prizes","description":"Speed, focus and a sequence of turns between you and the finish.","symbol":"▦","tag":"Speed / Puzzle"},
{"slug":"tangram-tangle","name":"Tangram Tangle","dept":"Science","category":"Science","entry":"Confirm","prize":"Prizes","description":"Reassemble shapes and find the solution in every angle.","symbol":"△","tag":"Geometry / Puzzle"},
{"slug":"math-escape","name":"Math Escape","dept":"Science","category":"Science","entry":"Confirm","prize":"Prizes","description":"Escape through mathematical clues and smart decisions.","symbol":"∑","tag":"Math / Challenge"}]
def home(request): return render(request,"fest/home.html",{"events":EVENTS[:6],"show_intro":True})
def events(request): return render(request,"fest/events.html",{"events":EVENTS})
def event_detail(request,slug):
 e=next((x for x in EVENTS if x["slug"]==slug),None)
 return render(request,"fest/event_detail.html",{"event":e}) if e else render(request,"fest/404.html",status=404)
def about(request): return render(request,"fest/about.html")
def schedule(request): return render(request,"fest/schedule.html")
def contact(request): return render(request,"fest/contact.html")

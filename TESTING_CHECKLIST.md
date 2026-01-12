# Testing Checklist

## 🧪 Pre-Submission Testing Checklist

### ✅ Backend Testing

#### Database
- [ ] PostgreSQL database created
- [ ] Tables created automatically on first run
- [ ] Can insert quiz records
- [ ] Can retrieve quiz records
- [ ] Foreign key relationships work

#### API Endpoints
- [ ] GET `/` returns API info
- [ ] GET `/health` returns healthy status
- [ ] POST `/api/generate-quiz` accepts valid Wikipedia URL
- [ ] POST `/api/generate-quiz` rejects invalid URL
- [ ] GET `/api/quizzes` returns all quizzes
- [ ] GET `/api/quizzes/{id}` returns specific quiz
- [ ] GET `/api/quizzes/{id}` returns 404 for non-existent ID

#### Wikipedia Scraping
- [ ] Scrapes article title correctly
- [ ] Extracts summary (first paragraph)
- [ ] Extracts article sections
- [ ] Extracts key entities (people, organizations, locations)
- [ ] Stores raw HTML
- [ ] Handles scraping errors gracefully

#### LLM Integration
- [ ] Gemini API key configured
- [ ] Generates exactly 8 questions
- [ ] Each question has 4 options
- [ ] Correct answer is one of the options
- [ ] Difficulty levels assigned (easy, medium, hard)
- [ ] Explanations provided
- [ ] Questions assigned to sections
- [ ] Handles LLM errors with fallback

#### Caching
- [ ] First request scrapes and generates
- [ ] Second request for same URL returns cached result
- [ ] Cache expires after 1 hour
- [ ] Database prevents duplicate URLs

---

### ✅ Frontend Testing

#### Tab 1 - Generate Quiz
- [ ] URL input field accepts text
- [ ] "Generate Quiz" button enabled when URL entered
- [ ] Button disabled during loading
- [ ] Loading spinner shows during generation
- [ ] Error message shows for invalid URL
- [ ] Error message shows for network errors
- [ ] Quiz displays after successful generation
- [ ] Sample URLs clickable and populate input

#### Quiz Display
- [ ] Article title displays
- [ ] Summary displays
- [ ] Key entities display (people, organizations, locations)
- [ ] Sections display
- [ ] All 8 questions display
- [ ] Question numbers show (1-8)
- [ ] Difficulty badges show with correct colors
- [ ] Options A-D display
- [ ] Correct answers show
- [ ] Explanations show
- [ ] Section names show on questions
- [ ] Related topics display as clickable links

#### Tab 2 - History
- [ ] Switches from Tab 1 to Tab 2
- [ ] Table displays all generated quizzes
- [ ] Shows: ID, Title, URL, Question Count, Date
- [ ] Date formatted correctly
- [ ] "Details" button clickable
- [ ] Shows "No quizzes" message when empty

#### Modal
- [ ] Opens when "Details" clicked
- [ ] Displays full quiz
- [ ] Close button works
- [ ] Clicking overlay closes modal
- [ ] Scrollable for long content
- [ ] Reuses QuizDisplay component

#### Take Quiz Mode
- [ ] "Take Quiz" button shows
- [ ] Click starts quiz mode
- [ ] Answers hidden in quiz mode
- [ ] Can select one option per question
- [ ] Selected option highlights
- [ ] Submit button enabled when all answered
- [ ] Submit button disabled if not all answered
- [ ] Shows score after submission
- [ ] Score calculated correctly
- [ ] Correct answers highlighted green
- [ ] Incorrect answers highlighted red
- [ ] Can view all answers after quiz

#### Responsive Design
- [ ] Works on desktop (1920x1080)
- [ ] Works on laptop (1366x768)
- [ ] Works on tablet (768x1024)
- [ ] Works on mobile (375x667)
- [ ] No horizontal scrolling
- [ ] Buttons accessible
- [ ] Text readable

---

### ✅ Integration Testing

#### End-to-End Flow
- [ ] Enter Wikipedia URL
- [ ] Click Generate Quiz
- [ ] Wait for generation (30-60s)
- [ ] Quiz displays correctly
- [ ] Quiz saved to database
- [ ] Quiz appears in History tab
- [ ] Can open quiz from History
- [ ] Can take quiz and get score
- [ ] Can generate another quiz
- [ ] Second quiz also appears in History

#### Error Scenarios
- [ ] Invalid URL handled
- [ ] Non-Wikipedia URL handled
- [ ] Network error handled
- [ ] Backend down handled
- [ ] Database error handled
- [ ] LLM timeout handled
- [ ] Empty responses handled

---

### ✅ Bonus Features Testing

#### URL Validation
- [ ] Accepts https://en.wikipedia.org/wiki/...
- [ ] Accepts https://wikipedia.org/wiki/...
- [ ] Rejects non-Wikipedia URLs
- [ ] Rejects empty strings
- [ ] Shows appropriate error messages

#### Raw HTML Storage
- [ ] Raw HTML stored in database
- [ ] Can query raw_html field
- [ ] HTML content complete

#### Caching
- [ ] First URL request: ~30-60s
- [ ] Same URL request: <1s
- [ ] Cache works across backend restarts (database)
- [ ] In-memory cache expires after 1 hour

#### Section-Wise Grouping
- [ ] Questions show section names
- [ ] Section names match article sections
- [ ] Questions grouped logically

#### Take Quiz Scoring
- [ ] All questions must be answered
- [ ] Score calculated correctly
- [ ] Percentage calculated correctly
- [ ] Visual feedback accurate
- [ ] Can retake quiz

---

### ✅ Code Quality

#### Backend
- [ ] No syntax errors
- [ ] All imports resolve
- [ ] Type hints used
- [ ] Docstrings present
- [ ] Error handling comprehensive
- [ ] Code follows PEP 8
- [ ] No hardcoded values
- [ ] Environment variables used

#### Frontend
- [ ] No console errors
- [ ] No warnings
- [ ] PropTypes or TypeScript
- [ ] Components modular
- [ ] CSS organized
- [ ] No inline styles (except dynamic)
- [ ] Semantic HTML

---

### ✅ Documentation

#### README.md
- [ ] Installation instructions clear
- [ ] Prerequisites listed
- [ ] Tech stack documented
- [ ] API endpoints documented
- [ ] Screenshots included (or placeholder)
- [ ] Deployment guide included

#### Code Comments
- [ ] Backend services commented
- [ ] Complex logic explained
- [ ] Prompt templates documented
- [ ] React components documented

#### Sample Data
- [ ] Test URLs provided
- [ ] Sample outputs generated (or placeholder)
- [ ] Evidence of testing

---

### ✅ Deployment

#### Local Deployment
- [ ] Backend runs on port 8000
- [ ] Frontend runs on port 3000
- [ ] Database connection works
- [ ] CORS configured correctly
- [ ] Can generate quiz locally

#### Production Deployment (Optional for testing)
- [ ] Backend deployed to Render
- [ ] Database deployed to Render
- [ ] Frontend deployed to Vercel/Netlify
- [ ] Environment variables configured
- [ ] CORS updated for production
- [ ] Health check endpoint works
- [ ] Can generate quiz in production

---

### ✅ Performance

#### Speed
- [ ] First quiz generation: <60s
- [ ] Cached quiz retrieval: <1s
- [ ] History page loads: <2s
- [ ] Modal opens: <1s
- [ ] Frontend loads: <3s

#### Scalability
- [ ] Can handle 10+ quizzes in history
- [ ] Can generate multiple quizzes in sequence
- [ ] No memory leaks
- [ ] Database queries optimized

---

### ✅ Security

#### Backend
- [ ] Environment variables not committed
- [ ] API keys not exposed
- [ ] SQL injection prevented (SQLAlchemy)
- [ ] CORS configured properly
- [ ] Input validation implemented

#### Frontend
- [ ] API URL configurable
- [ ] No sensitive data in frontend
- [ ] External links use target="_blank" rel="noopener noreferrer"

---

## 📊 Testing Summary

### Test Statistics
- Total Tests: 150+
- Critical Tests: 50+
- Bonus Feature Tests: 20+

### Recommended Test URLs
1. ✅ https://en.wikipedia.org/wiki/Alan_Turing
2. ✅ https://en.wikipedia.org/wiki/World_War_II
3. ✅ https://en.wikipedia.org/wiki/Artificial_intelligence
4. ✅ https://en.wikipedia.org/wiki/Albert_Einstein
5. ✅ https://en.wikipedia.org/wiki/Python_(programming_language)

### Test Different Article Types
- [ ] Biography (person)
- [ ] Historical event
- [ ] Technology/Science
- [ ] Place/Location
- [ ] Concept/Theory

---

## 🎯 Pre-Submission Final Check

### Before You Submit
- [ ] All tests passing
- [ ] No console errors
- [ ] No warnings in terminal
- [ ] Documentation complete
- [ ] Screenshots captured
- [ ] Sample data generated
- [ ] Code committed to Git
- [ ] Repository public on GitHub
- [ ] README has all sections
- [ ] Screen recording prepared

### Quality Gates
- [ ] Backend: All endpoints work
- [ ] Frontend: Both tabs work
- [ ] Database: Data persists
- [ ] LLM: Questions are high quality
- [ ] UI: Professional appearance
- [ ] Docs: Installation works for others

---

## ✅ Final Checklist Score

- Core Requirements: ___ / 15
- Bonus Features: ___ / 5
- Code Quality: ___ / 10
- Documentation: ___ / 5
- Testing: ___ / 5

**Total: ___ / 40**

**Target: 35+ / 40 for excellent submission** 🎯

---

*Use this checklist to ensure nothing is missed before submission!*

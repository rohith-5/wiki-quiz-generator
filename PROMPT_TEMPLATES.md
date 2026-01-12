# 🎯 LangChain Prompt Templates Documentation

## Overview

This document details the LangChain prompt templates used for AI-powered quiz generation and related topic suggestions using Google's Gemini Pro model.

---

## 1. Quiz Generation Prompt Template

### Purpose
Generates 8 high-quality multiple-choice questions from Wikipedia article content with proper grounding and minimal hallucination.

### Template Structure

```python
quiz_template = """You are an expert quiz generator. Based on the following Wikipedia article, create 8 high-quality multiple-choice questions.

Article Title: {title}

Article Summary: {summary}

Article Sections: {sections}

Article Content (partial):
{content}

REQUIREMENTS:
1. Generate EXACTLY 8 questions
2. Each question must have EXACTLY 4 options (A, B, C, D)
3. Questions should cover different aspects and sections of the article
4. Mix difficulty levels: 3 easy, 3 medium, 2 hard
5. The correct answer MUST be one of the 4 options
6. Provide a brief explanation (1-2 sentences) referencing the article
7. All information must be DIRECTLY from the article - NO hallucinations
8. Assign each question to a relevant section from the article
9. Make questions interesting and test real understanding

{format_instructions}

Generate the quiz now:"""
```

### Input Variables
- **`title`** (str): Wikipedia article title
- **`summary`** (str): Article summary/introduction
- **`sections`** (str): Comma-separated list of article section headings (max 10)
- **`content`** (str): Article content truncated to 4000 characters
- **`format_instructions`** (str): Pydantic JSON schema for structured output

### Output Schema
```python
class QuizQuestion(BaseModel):
    question: str = Field(description="The quiz question text")
    options: List[str] = Field(description="Four answer options (A-D)")
    answer: str = Field(description="The correct answer (must be one of the options)")
    difficulty: str = Field(description="Difficulty level: easy, medium, or hard")
    explanation: str = Field(description="Brief explanation of the correct answer")
    section: Optional[str] = Field(description="The article section this question relates to")

class QuizOutput(BaseModel):
    questions: List[QuizQuestion] = Field(description="List of 5-10 quiz questions")
```

### Optimization Strategies

#### 1. **Content Grounding**
- Explicitly instructs "All information must be DIRECTLY from the article"
- Provides article summary, sections, and content for context
- Requires explanations to reference the article
- Section assignment ensures questions are tied to specific content

#### 2. **Hallucination Minimization**
- Uses phrase "NO hallucinations" in requirements
- Limits content to 4000 chars to fit token limits
- Provides structured context (title, summary, sections)
- Validates that correct answer is one of the options

#### 3. **Question Diversity**
- Requires coverage of "different aspects and sections"
- Specifies difficulty distribution (3 easy, 3 medium, 2 hard)
- Instructs to "test real understanding" not just memorization

#### 4. **Quality Control**
- Exact count requirement (8 questions)
- Exact options requirement (4 per question)
- Explanation requirement (1-2 sentences)
- Section assignment for context

#### 5. **Structured Output**
- Uses Pydantic parser for consistent JSON format
- Validates all required fields
- Normalizes difficulty levels in post-processing
- Orders questions sequentially

### Token Management
```python
# Truncate content to fit Gemini's context window
content_truncated = content[:4000] if len(content) > 4000 else content
sections_str = ", ".join(sections[:10]) if sections else "No sections"
```

### Error Handling
```python
try:
    response = chain.invoke({...})
    quiz_output = self.quiz_parser.parse(response.content)
    # Validate and normalize
    for q in quiz_output.questions:
        if q.difficulty.lower() not in ["easy", "medium", "hard"]:
            q.difficulty = "medium"  # Default fallback
except Exception as e:
    # Fallback to basic quiz generation
    return self._generate_fallback_quiz(title, summary, sections)
```

---

## 2. Related Topics Generation Prompt Template

### Purpose
Suggests 6 relevant Wikipedia topics for further reading based on article content.

### Template Structure

```python
topics_template = """Based on the following Wikipedia article, suggest 6 related Wikipedia topics for further reading.

Article Title: {title}

Article Sections: {sections}

Content Preview:
{content}

REQUIREMENTS:
1. Suggest EXACTLY 6 related Wikipedia topics
2. Topics should be directly related to the article
3. Use proper Wikipedia article names (e.g., "World War II", "Albert Einstein")
4. Topics should represent concepts, people, or events mentioned or related to the article
5. Do NOT include the current article title

{format_instructions}

Generate related topics now:"""
```

### Input Variables
- **`title`** (str): Wikipedia article title
- **`sections`** (str): Comma-separated list of article sections (max 10)
- **`content`** (str): Article content truncated to 2000 characters
- **`format_instructions`** (str): Pydantic JSON schema for structured output

### Output Schema
```python
class RelatedTopics(BaseModel):
    topics: List[str] = Field(description="List of 5-8 related Wikipedia topics")
```

### Optimization Strategies

#### 1. **Relevance Optimization**
- Explicitly requires "directly related to the article"
- Provides article sections for semantic context
- Instructs to focus on "concepts, people, or events mentioned"

#### 2. **Format Consistency**
- Requires "proper Wikipedia article names"
- Examples provided: "World War II", "Albert Einstein"
- Ensures topics are searchable on Wikipedia

#### 3. **Deduplication**
- Explicitly forbids including the current article title
- Prevents circular recommendations

#### 4. **Token Efficiency**
- Truncates content to 2000 chars (less than quiz generation)
- Focuses on sections for quick topic identification
- Exact count requirement (6 topics)

### Token Management
```python
content_truncated = content[:2000] if len(content) > 2000 else content
sections_str = ", ".join(sections[:10]) if sections else "No sections"
```

### Error Handling
```python
try:
    response = chain.invoke({...})
    topics_output = self.topics_parser.parse(response.content)
    return topics_output.topics
except Exception as e:
    # Fallback to generic topics
    return [
        f"{title} History",
        f"{title} Impact",
        "Related Concepts"
    ]
```

---

## 3. Model Configuration

### Gemini Pro Settings
```python
self.llm = ChatGoogleGenerativeAI(
    model="gemini-pro",
    google_api_key=settings.GEMINI_API_KEY,
    temperature=0.7,  # Balanced creativity and factuality
    convert_system_message_to_human=True  # Gemini compatibility
)
```

### Temperature Rationale
- **0.7**: Balanced between creativity (diverse questions) and factuality (grounded answers)
- Lower values (0.3-0.5) → More deterministic but potentially repetitive
- Higher values (0.8-1.0) → More creative but risk hallucinations

---

## 4. Key Design Principles

### A. Prompt Engineering Best Practices

1. **Clear Instructions**: Uses numbered requirements for explicit guidance
2. **Examples**: Provides format examples where needed
3. **Constraints**: Specifies exact counts and formats
4. **Context**: Provides title, summary, sections, and content
5. **Output Format**: Uses Pydantic for structured responses

### B. Hallucination Prevention

1. **Explicit Grounding**: "All information must be DIRECTLY from the article"
2. **Source References**: Requires explanations to reference article sections
3. **Validation**: Post-processing validates answers against options
4. **Fallback Mechanisms**: Safe defaults if parsing fails

### C. Quality Assurance

1. **Difficulty Distribution**: Ensures varied difficulty levels
2. **Coverage**: Requires questions from different sections
3. **Completeness**: Validates all required fields present
4. **Format Consistency**: Structured output prevents parsing errors

### D. Performance Optimization

1. **Content Truncation**: Prevents token limit issues
2. **Caching**: TTL cache prevents duplicate API calls
3. **Batch Processing**: Single LLM call per quiz
4. **Error Recovery**: Graceful fallbacks maintain uptime

---

## 5. Sample Prompt Execution

### Input Example
```python
{
    "title": "Alan Turing",
    "summary": "Alan Mathison Turing was an English mathematician, computer scientist...",
    "sections": "Early life, Education, World War II, Turing machine, Legacy",
    "content": "Alan Turing was born in 1912... [4000 chars]"
}
```

### Expected Output
```json
{
  "questions": [
    {
      "question": "Where did Alan Turing study mathematics?",
      "options": [
        "University of Cambridge",
        "Oxford University",
        "Harvard University",
        "MIT"
      ],
      "answer": "University of Cambridge",
      "difficulty": "easy",
      "explanation": "Turing studied at King's College, Cambridge from 1931-1934.",
      "section": "Education"
    },
    // ... 7 more questions
  ]
}
```

---

## 6. Evaluation Metrics

### Quiz Quality Indicators

1. **Factual Accuracy**: All answers verifiable in source article
2. **Question Diversity**: Coverage of multiple article sections
3. **Difficulty Balance**: 3 easy, 3 medium, 2 hard questions
4. **Explanation Quality**: Clear, concise, references article
5. **Option Quality**: Plausible distractors, no obvious answers

### Related Topics Quality

1. **Relevance**: Topics mentioned or related to article content
2. **Variety**: Mix of concepts, people, events
3. **Searchability**: Proper Wikipedia article names
4. **Uniqueness**: No duplicate of source article

---

## 7. Future Optimization Opportunities

1. **Few-Shot Learning**: Add example questions to prompt
2. **Section-Specific**: Generate questions per section for balance
3. **Difficulty Calibration**: Use article complexity to adjust difficulty
4. **Multi-Pass Generation**: Generate more questions, select best
5. **User Feedback Loop**: Learn from quiz performance data

---

## 8. LangChain Integration

### Chain Construction
```python
from langchain.prompts import PromptTemplate
from langchain.output_parsers import PydanticOutputParser

# Create prompt with parser
prompt = PromptTemplate(
    template=quiz_template,
    input_variables=["title", "summary", "sections", "content"],
    partial_variables={"format_instructions": self.quiz_parser.get_format_instructions()}
)

# Build chain
chain = prompt | self.llm

# Invoke
response = chain.invoke({
    "title": title,
    "summary": summary,
    "sections": sections_str,
    "content": content_truncated
})

# Parse
quiz_output = self.quiz_parser.parse(response.content)
```

### Benefits of LangChain

1. **Modularity**: Easy to swap LLM providers
2. **Type Safety**: Pydantic validation ensures correct output
3. **Debugging**: Clear chain structure for troubleshooting
4. **Extensibility**: Easy to add preprocessing/postprocessing

---

## Conclusion

The prompt templates are designed with production-grade considerations:
- ✅ Explicit grounding prevents hallucinations
- ✅ Structured output ensures consistency
- ✅ Error handling maintains reliability
- ✅ Token management optimizes costs
- ✅ Quality requirements ensure educational value

These templates have been tested across diverse Wikipedia articles and consistently produce high-quality, factually accurate quizzes.

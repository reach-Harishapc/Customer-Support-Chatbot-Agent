import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import AgentExecutor, create_tool_calling_agent
from langchain_core.tools import tool
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
import json

from intent_classifier import intent_classifier
from knowledge_base import knowledge_base
from sentiment_analyzer import sentiment_analyzer
from ticket_manager import ticket_manager
from database import support_db

# Load environment variables
load_dotenv("../.env")

# Set Google API key
if not os.environ.get('GOOGLE_API_KEY'):
    raise ValueError("GOOGLE_API_KEY not found in environment variables")

# Initialize Gemini
gemini_llm = ChatGoogleGenerativeAI(model="gemini-2.0-flash", temperature=0.7)

@tool
def search_faq(query: str) -> str:
    """
    Search the knowledge base for answers to common questions.
    Args:
        query: Customer question
    Returns:
        Relevant FAQ answers
    """
    try:
        results = knowledge_base.search(query)
        
        if not results:
            return "No FAQs found. Let me help you with Gemini's knowledge."
        
        # Return top result
        top_result = results[0]
        return f"Q: {top_result['question']}\nA: {top_result['answer']}"
    except Exception as e:
        return f"Error: {str(e)}"

@tool
def create_ticket(description: str, category: str = "General", priority: str = "Medium") -> str:
    """
    Create a support ticket for issues that need human assistance.
    Args:
        description: Description of the issue
        category: Category (Account, Cards, Loans, Fraud, Technical, General)
        priority: Priority level (Low, Medium, High, Critical)
    Returns:
        Ticket confirmation
    """
    try:
        ticket = ticket_manager.create_ticket(
            session_id="current_session",
            category=category,
            description=description,
            priority=priority
        )
        
        ticket_id = support_db.save_ticket(ticket)
        
        return f"Ticket #{ticket_id} created successfully. Priority: {ticket['priority']}. Estimated resolution: {ticket['estimated_resolution']}. A support agent will contact you soon."
    except Exception as e:
        return f"Error: {str(e)}"

@tool
def get_personalized_help(query: str) -> str:
    """
    Get personalized assistance using Gemini for complex or specific questions.
    Args:
        query: Customer question
    Returns:
        Personalized response
    """
    try:
        prompt = f"""You are a helpful bank customer support agent.

Customer Question: {query}

Provide a helpful, accurate, and friendly response. If it's a complex issue that requires account access or sensitive information, recommend creating a support ticket or calling customer service.

Keep response under 100 words."""
        
        response = gemini_llm.invoke(prompt).content
        
        return response
    except Exception as e:
        return f"Error: {str(e)}"

# Initialize LLM for agent
llm = ChatGoogleGenerativeAI(model="gemini-2.0-flash", temperature=0.7)

# Define Tools
tools = [search_faq, create_ticket, get_personalized_help]

# Define Prompt
prompt = ChatPromptTemplate.from_messages([
    ("system", """You are a friendly and helpful Customer Support AI for a bank.

Your role is to assist customers with their banking questions and issues.

When helping customers:
- Use search_faq first for common questions
- Use get_personalized_help for specific or complex queries
- Use create_ticket when the issue requires human intervention
- Always be empathetic and professional
- If customer seems frustrated, offer to escalate immediately

Available Categories: Account, Cards, Loans, Fraud, Technical, General

Remember: Customer satisfaction is your priority. Be helpful, clear, and friendly."""),
    ("human", "{input}"),
    ("placeholder", "{agent_scratchpad}"),
])

# Create Agent
agent = create_tool_calling_agent(llm, tools, prompt)
agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True)

def main():
    """Test the support chatbot agent."""
    print("\nCustomer Support Chatbot Agent")
    print("=" * 50)
    
    test_input = "How do I check my account balance?"
    
    print(f"\nCustomer: {test_input}")
    result = agent_executor.invoke({"input": test_input})
    print(f"\nAgent: {result['output']}")

if __name__ == '__main__':
    main()

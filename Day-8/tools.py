import csv
from pathlib import Path
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain.tools import tool
import chromadb

load_dotenv()
llm = ChatGroq(model='openai/gpt-oss-120b', temperature=0.2, max_retries=2)
MENU = {'rule book': 50, 'white book': 50, 'pencil': 5}
# Weekday hours are workshop sample values; Sunday is from the supplied tests.
HOURS = {day: '9 am to 8 pm' for day in ('monday','tuesday','wednesday','thursday','friday','saturday')}
HOURS['sunday'] = '10 am to 5 pm'
FAQS = {
 'delivery': 'For delivery to Kakinada or other locations, check with the owner.',
 'notice': 'Orders require 24 hours notice.',
 'discount': 'For every five rule books purchased, one additional rule book is free. Quantities divisible by six include the free books.',
 'white_book': 'A white book costs Rs 50.',
 'pencil': 'A pencil costs Rs 5.',
 'sunday': 'Sunday opening hours are 10 am to 5 pm.',
 'approval': 'The owner must approve every order before confirmation.',
 'pickup': 'The customer must provide a pickup date.',
 'invoice': 'An invoice is issued after owner approval.',
 'payment': 'Check with the owner for payment options.',
 'returns': 'Check with the owner for return or cancellation policies.',
 'availability': 'Check with the owner for stock availability and special requests.',
}

def calculate_total(item: str, qty: int) -> int:
    if item not in MENU or type(qty) is not int or qty < 1:
        raise ValueError('Invalid product or quantity')
    return MENU[item] * (qty - qty // 6 if item == 'rule book' else qty)

@tool
def get_price(item: str, qty: int = 1) -> str:
    """Calculate total price for rule book, white book or pencil, including discounts."""
    item = item.lower().strip()
    try:
        return f'{qty} x {item} = Rs {calculate_total(item, qty)}'
    except ValueError:
        return 'Invalid product or quantity. Products: ' + ', '.join(MENU)

@tool
def is_open(day: str) -> str:
    """Return bookstore opening hours for a weekday."""
    return HOURS.get(day.lower().strip(), 'Invalid day')

@tool
def search_faq(question: str) -> str:
    """Retrieve bookstore policies and FAQs from persistent ChromaDB."""
    client = chromadb.PersistentClient(path='data/chroma')
    faq = client.get_or_create_collection(name='knowledge_book_store_faq')
    faq.upsert(ids=list(FAQS), documents=list(FAQS.values()))
    return '\n'.join(faq.query(query_texts=[question], n_results=3)['documents'][0])

def save_order(order: dict, path='data/orders.csv') -> None:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = ['name','item','qty','date','total']
    if path.exists() and path.stat().st_size:
        with path.open(newline='', encoding='utf-8') as f:
            if next(csv.reader(f)) != fields:
                raise ValueError('Unexpected CSV header; preserve the existing file.')
    new = not path.exists() or not path.stat().st_size
    with path.open('a', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        if new: writer.writeheader()
        writer.writerow(order)

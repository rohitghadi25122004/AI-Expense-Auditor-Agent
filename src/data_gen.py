import pandas as pd
from faker import Faker
import random
import os
from datetime import datetime, timedelta

# Initialize Faker
fake = Faker('en_IN')

def generate_mock_data(output_path='data/sample_expenses.csv', num_records=500):
    # Ensure directory exists
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    data = []
    
    # Define realistic pools for high-quality data
    business_merchants = {
        'Software': ['AWS Cloud Services', 'GitHub Enterprise', 'Slack Technologies', 'Zoom Video Communications', 'Atlassian Jira', 'Microsoft Azure', 'Datadog Monitoring'],
        'Travel': ['Indigo Airlines', 'Air India', 'Uber India', 'Ola Cabs', 'MakeMyTrip Business', 'Taj Hotels', 'Marriott International'],
        'Meals': ['Taj Mahal Hotel - Dining', 'Swiggy Corporate', 'Zomato for Business', 'Social Offline', 'Blue Tokai Coffee Roasters', 'Haldiram\'s'],
        'Office Supplies': ['Amazon Business India', 'Staples', 'Dell Technologies', 'HP India', 'Lenskart (Corporate Eye Check)', 'Urban Ladder']
    }
    
    descriptions = {
        'Software': [
            'Monthly subscription for team collaboration',
            'Cloud infrastructure hosting for production environment',
            'Annual license renewal for development tools',
            'API usage fees for third-party integrations',
            'Security suite subscription for employee laptops'
        ],
        'Travel': [
            'Flight to Bangalore for client meeting',
            'Cab from airport to hotel - Q3 Sales Kickoff',
            'Accommodation for 2 nights - Tech Conference',
            'Intercity train travel for branch audit',
            'Auto-rickshaw reimbursement for local commute'
        ],
        'Meals': [
            'Team lunch for project milestone celebration',
            'Dinner with potential client from ABC Corp',
            'Coffee and snacks for departmental brainstorming',
            'Working lunch during weekend deployment',
            'Overtime dinner for finance team'
        ],
        'Office Supplies': [
            'Ergonomic chairs for new joiners',
            'Stationery and printing supplies for Marketing',
            'Laptop accessories (chargers and mice)',
            'Breakroom supplies (tea, coffee, snacks)',
            'Monitor stands for Engineering team'
        ]
    }
    
    departments = ['Product Engineering', 'Global Sales', 'Brand Marketing', 'Talent Acquisition', 'Financial Planning', 'Legal & Compliance', 'Operations']
    project_codes = ['PRJ-ALPHA', 'PRJ-BETA', 'PRJ-GAMMA', 'PRJ-DELTA', 'CORP-GEN']
    payment_methods = ['Corporate Card', 'Personal Card', 'Cash', 'Direct Bill']
    approval_statuses = ['Pending', 'Approved', 'Flagged', 'Awaiting Receipt']
    
    # 1. Generate 470 normal records
    for i in range(470):
        category = random.choice(list(business_merchants.keys()))
        merchant = random.choice(business_merchants[category])
        desc = random.choice(descriptions[category])
        
        # Add random variations to descriptions for realism
        if random.random() > 0.7:
            desc += f" - Project {random.choice(['Alpha', 'Beta', 'Gamma', 'Titan'])}"
            
        amount = random.randint(300, 15000) if category != 'Software' else random.randint(5000, 45000)
        tax = round(amount * 0.18, 2)  # 18% GST
            
        data.append({
            "Transaction_ID": f"TXN-{2026000 + i}",
            "Date": fake.date_between(start_date='-45d', end_date='today').strftime('%Y-%m-%d'),
            "Employee_Name": fake.name(),
            "Department": random.choice(departments),
            "Project_Code": random.choice(project_codes),
            "Merchant": merchant,
            "Category": category,
            "Amount": amount,
            "Tax_Amount": tax,
            "Currency": "INR",
            "Payment_Method": random.choice(payment_methods),
            "Description": desc,
            "Approval_Status": random.choice(['Approved', 'Approved', 'Pending']) # Mostly approved
        })
        
    # 2. Inject 30 High-Quality Policy Violations
    violations = []
    
    # Violation 1: Massive Meals (5 records)
    for i in range(5):
        amount = random.randint(4500, 12000)
        violations.append({
            "Transaction_ID": f"VIOL-M-{i}",
            "Date": fake.date_between(start_date='-30d', end_date='today').strftime('%Y-%m-%d'),
            "Employee_Name": fake.name(),
            "Department": random.choice(departments),
            "Project_Code": random.choice(project_codes),
            "Merchant": "Fine Dining & Spirits",
            "Category": "Meals",
            "Amount": amount,
            "Tax_Amount": round(amount * 0.18, 2),
            "Currency": "INR",
            "Payment_Method": "Corporate Card",
            "Description": "Team dinner at expensive rooftop bar (Policy limit ₹2000)",
            "Approval_Status": "Pending"
        })
        
    # Violation 2: Late Night "Suspicious" Cabs (5 records)
    for i in range(5):
        amount = random.randint(1200, 2500)
        violations.append({
            "Transaction_ID": f"VIOL-U-{i}",
            "Date": (datetime.now() - timedelta(days=random.randint(1, 30))).replace(hour=random.choice([1, 2, 3]), minute=random.randint(0, 59)).strftime('%Y-%m-%d %H:%M:%S'),
            "Employee_Name": fake.name(),
            "Department": random.choice(departments),
            "Project_Code": "CORP-GEN",
            "Merchant": "Uber India",
            "Category": "Travel",
            "Amount": amount,
            "Tax_Amount": round(amount * 0.05, 2),
            "Currency": "INR",
            "Payment_Method": "Personal Card",
            "Description": "Cab ride from night club area back home",
            "Approval_Status": "Pending"
        })
        
    # Violation 3: High-value items with blank/vague descriptions (10 records)
    for i in range(10):
        amount = random.randint(52000, 95000)
        violations.append({
            "Transaction_ID": f"VIOL-V-{i}",
            "Date": fake.date_between(start_date='-30d', end_date='today').strftime('%Y-%m-%d'),
            "Employee_Name": fake.name(),
            "Department": random.choice(departments),
            "Project_Code": random.choice(project_codes),
            "Merchant": "Croma Electronics",
            "Category": "Office Supplies",
            "Amount": amount,
            "Tax_Amount": round(amount * 0.18, 2),
            "Currency": "INR",
            "Payment_Method": "Corporate Card",
            "Description": "" if i % 2 == 0 else "Misc electronics for office",
            "Approval_Status": "Pending"
        })
        
    # Violation 4: Blatant Personal Expenses (10 records)
    personal = [
        ('Steam Games', 'Software', 4500, 'Purchase of Elden Ring and DLC'),
        ('Netflix India', 'Software', 799, 'Premium Monthly Subscription'),
        ('Zara Mall of India', 'Office Supplies', 12500, 'Work Blazers and shirts'),
        ('PlayStation Store', 'Software', 5000, 'PS Plus Annual Membership'),
        ('Apple App Store', 'Software', 1500, 'In-app purchases for Candy Crush'),
        ('BookMyShow', 'Travel', 2400, 'Tickets for weekend movie'),
        ('Amazon.in Personal', 'Office Supplies', 18000, 'Home Kitchen Appliance'),
        ('Disney+ Hotstar', 'Software', 1499, 'Yearly subscription'),
        ('Lenskart Personal', 'Office Supplies', 8000, 'Contact lenses and sunglasses'),
        ('Gold Gym Membership', 'Meals', 25000, 'Annual Gym subscription')
    ]
    for i, (merch, cat, amt, desc) in enumerate(personal):
        violations.append({
            "Transaction_ID": f"VIOL-P-{i}",
            "Date": fake.date_between(start_date='-30d', end_date='today').strftime('%Y-%m-%d'),
            "Employee_Name": fake.name(),
            "Department": random.choice(departments),
            "Project_Code": "CORP-GEN",
            "Merchant": merch,
            "Category": cat,
            "Amount": amt,
            "Tax_Amount": round(amt * 0.18, 2),
            "Currency": "INR",
            "Payment_Method": "Corporate Card",
            "Description": desc,
            "Approval_Status": "Pending"
        })
        
    data.extend(violations)
    
    # Shuffle and save
    df = pd.DataFrame(data)
    df = df.sample(frac=1).reset_index(drop=True)
    df.to_csv(output_path, index=False)
    print(f"Success: Hyper-realistic data with {len(df)} rows generated at {output_path}")

if __name__ == "__main__":
    generate_mock_data()


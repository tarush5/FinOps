import random
from datetime import datetime, timedelta
import pandas as pd
import os

class SampleGenerator:
    def __init__(self, output_dir="uploads"):
        self.output_dir = output_dir
        os.makedirs(self.output_dir, exist_ok=True)
        
    def generate(self, num_records=10000):
        data = []
        base_date = datetime.now() - timedelta(days=30)
        
        for i in range(num_records):
            amount = round(random.uniform(10.0, 5000.0), 2)
            data.append({
                "txn_id": f"TXN-{100000+i}",
                "amount": amount,
                "date": (base_date + timedelta(days=random.randint(0, 30))).strftime("%Y-%m-%d"),
                "status": random.choice(["SUCCESS", "PENDING", "FAILED"]),
                "source": random.choice(["bank", "gateway", "erp"])
            })
            
        df = pd.DataFrame(data)
        
        # Split into 5 files
        chunk_size = num_records // 5
        for j in range(5):
            chunk = df.iloc[j*chunk_size:(j+1)*chunk_size]
            chunk.to_excel(os.path.join(self.output_dir, f"sample_data_part{j+1}.xlsx"), index=False)
            
        return f"Generated {num_records} records across 5 files."

if __name__ == "__main__":
    sg = SampleGenerator()
    print(sg.generate())

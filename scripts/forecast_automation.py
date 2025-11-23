"""Automation script placeholder for retail sales forecasting.

Once your notebooks are stable, you can move the core forecasting logic into this
script and schedule it (e.g., using cron or Task Scheduler) to run periodically.
"""

import pandas as pd

def main():
    # Example: load cleaned data
    df = pd.read_csv('../data/sales_clean.csv')
    print('Loaded cleaned data:', df.shape)

if __name__ == '__main__':
    main()

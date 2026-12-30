# import os
# import sys

# sys.path.insert(0, os.path.abspath('..'))

from preprocessing import preprocess_data
from update_db import store_data
from analysis import perform_analysis

def main():
    print('========================================')
    print("E-Commerce Data Processing Piprline")
    print('========================================')

    #  step 1: preprocess data
    print("\n Database Preprocessing")
    preprocess_data()

    #step 2: store data into database
    print("\nDatabase storage")
    store_data()

    # step 3: perform Analysis
    print("\nData Analysis")
    perform_analysis()


    print('\n========================================')
    print("Pipeline executed successfully")
    print('========================================')

if(__name__) == "__main__":
    main()
# Payout Check

Reconcile two CSV exports. Sum split payouts and refunds by order ID, then list missing and mismatched rows. Delta equals sales minus payouts. Separate the two tables with a blank line. Use one currency and at most two decimals.

## Run locally

Python 3.12, standard library only.

    python3 run.py --test
    python3 run.py < input.txt

## Input example

    order_id,amount
    A,12.20
    B,8
    
    order_id,amount
    A,12.10
    C,5

## Expected output

    order_id,status,sales,payout,delta
    A,mismatch,12.20,12.10,0.10
    B,missing_payout,8.00,0.00,8.00
    C,missing_sale,0.00,5.00,-5.00

AI-assisted implementation. Uses text input only. Review before relying on results.

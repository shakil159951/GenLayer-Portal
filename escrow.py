# GenLayer Simple Escrow Intelligent Contract

A lightweight Intelligent Contract built for GenLayer that facilitates secure peer-to-peer transactions with an arbiter option.

## Features
- **Escrow Mechanism:** Securely holds funds until delivery is confirmed.
- **Arbiter Intervention:** Allows a neutral party to resolve disputes by releasing funds or issuing refunds.
- **State Management:** Tracks contract status (`Pending`, `Completed`, `Refunded`).

## How to Deploy
1. Load `escrow.py` into the GenLayer CLI / Studio.
2. Initialize with `seller` and `arbiter` addresses.
3. Call `confirm_delivery()` to release funds or `refund_buyer()` to revert.

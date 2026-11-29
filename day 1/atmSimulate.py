# Simulate an ATM cash withdrawal workflow assessing daily limits and account balance.


class ATMWorkflow:
    def __init__(self, initial_balance: float, daily_limit: float):
        self.balance = initial_balance
        self.daily_limit = daily_limit
        self.total_withdrawn_today = 0.0

    def withdraw_cash(self, amount: int) -> tuple[bool, str]:
        """Processes an ATM withdrawal request after verifying account limits."""
        # 1. Check for valid positive increments
        if amount <= 0:
            return False, "Transaction Failed: Invalid withdrawal amount."
            
        # 2. Note Multiplicity Check (Ensures ATM can physically dispense it)
        if amount % 10 != 0:
            return False, "Transaction Failed: Amount must be a multiple of $10 or $20."
            
        # 3. Daily Limit Verification
        if self.total_withdrawn_today + amount > self.daily_limit:
            remaining_limit = self.daily_limit - self.total_withdrawn_today
            return False, f"Transaction Failed: Daily limit exceeded. You can withdraw up to ${remaining_limit:.2f} more today."
            
        # 4. Account Balance Verification
        if amount > self.balance:
            return False, f"Transaction Failed: Insufficient funds. Your current balance is ${self.balance:.2f}."
            
        # 5. Execute Transaction State Change
        self.balance -= amount
        self.total_withdrawn_today += amount
        return True, f"Transaction Successful: Dispensing ${amount}. Remaining Balance: ${self.balance:.2f}."

# ---- Running the ATM Simulator ----
# Initialize ATM account with $2,500 balance and an $800 daily limit
atm = ATMWorkflow(initial_balance=2500.00, daily_limit=800.00)

# Simulate consecutive user requests
requests = [45, 900, 500, 400]

print("=== ATM Transaction Logs ===")
for req in requests:
    print(f"\nRequesting: ${req}")
    success, message = atm.withdraw_cash(req)
    print(message)

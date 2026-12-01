# ============================================================
# Accounts Merge  (LeetCode 721 - Medium)
# ============================================================
# Each account = [name, email1, email2, ...].
# Accounts belonging to the same person share at least one email.
# Merge all accounts of the same person.
#
# DSU approach:
#   - Map each email to an index
#   - Union all emails within the same account (first email = root)
#   - Group emails by their DSU root → one group per person
#
# Time: O(n·k·α(n))  n=accounts, k=avg emails per account
# ============================================================

from collections import defaultdict
from typing import List


class UnionFind:
    def __init__(self, n: int):
        self.parent = list(range(n))
        self.rank   = [0] * n

    def find(self, x: int) -> int:
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x: int, y: int) -> None:
        rx, ry = self.find(x), self.find(y)
        if rx == ry: return
        if self.rank[rx] < self.rank[ry]: rx, ry = ry, rx
        self.parent[ry] = rx
        if self.rank[rx] == self.rank[ry]: self.rank[rx] += 1


def accounts_merge(accounts: List[List[str]]) -> List[List[str]]:
    email_to_idx  = {}   # email → unique index
    email_to_name = {}   # email → account name

    # Assign indices to all emails
    idx = 0
    for account in accounts:
        name = account[0]
        for email in account[1:]:
            if email not in email_to_idx:
                email_to_idx[email]  = idx
                email_to_name[email] = name
                idx += 1

    uf = UnionFind(idx)

    # Union all emails within the same account
    for account in accounts:
        first_idx = email_to_idx[account[1]]
        for email in account[2:]:
            uf.union(first_idx, email_to_idx[email])

    # Group emails by their root
    root_to_emails = defaultdict(list)
    for email, i in email_to_idx.items():
        root = uf.find(i)
        root_to_emails[root].append(email)

    # Build result: [name] + sorted emails
    result = []
    for root, emails in root_to_emails.items():
        name = email_to_name[emails[0]]
        result.append([name] + sorted(emails))

    return result


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    accounts = [
        ["John","johnsmith@mail.com","john_newyork@mail.com"],
        ["John","johnsmith@mail.com","john00@mail.com"],
        ["Mary","mary@mail.com"],
        ["John","johnnybravo@mail.com"]
    ]
    merged = accounts_merge(accounts)
    for acc in merged:
        print(acc)
    # John: johnsmith, john_newyork, john00 merged
    # Mary: mary
    # John: johnnybravo (separate)

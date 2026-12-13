from collections import defaultdict, deque

class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        
        # Step 1: build the graph
        graph = defaultdict(list) # stores each email's neighbors
        email_to_name = {} # stores the owner's name for each email

        for account in accounts:
            name = account[0] # name
            emails = account[1:] # splices the rest of list of emails
            first_email = emails[0] # looks at the first email

            graph[first_email] # ensures every account's first email is in the list 

            for email in emails:
                email_to_name[email] = name

                if email != first_email:
                    graph[first_email].append(email)
                    graph[email].append(first_email)

        # Step 2: initialize BFS
        visited = set() # keeps track of emails we've alr explored
        result = [] # stores the final merged accounts

        for email in graph:
            if email not in visited:
                queue = deque([email])
                visited.add(email)
                group = []
        
                # BFS
                while queue:
                    current = queue.popleft()
                    group.append(current)

                    for neighbor in graph[current]:
                        if neighbor not in visited:
                            visited.add(neighbor)
                            queue.append(neighbor)

                # Step 4: construct merged account
                name = email_to_name[email]
                result.append([name] + sorted(group))

        return result



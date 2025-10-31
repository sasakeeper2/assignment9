class Person:
    '''
    A class representing a person in a social network.
    Attributes:
        name (str): The name of the person.
        friends (list): A list of friends (Person objects).
    Methods:
        add_friend(friend): Adds a friend to the person's friend list.
   '''
    
    def __init__(self, name):
        """Create a Person with a name and an empty friends list."""
        self.name = name
        self.friends = []

    def add_friend(self, friend):
        """Add a Person instance to this person's friends list.

        Prevent adding duplicates and prevent adding self.
        """
        if not isinstance(friend, Person):
            raise TypeError("friend must be a Person instance")
        if friend is self:
            # Do not allow a person to befriend themselves
            return
        if friend in self.friends:
            # Already friends, do nothing
            return
        self.friends.append(friend)


class SocialNetwork:
    '''
    A class representing a social network.
    Attributes:
        people (dict): A dictionary mapping names to Person objects.
    Methods:
        add_person(name): Adds a new person to the network.
        add_friendship(person1_name, person2_name): Creates a friendship between two people.
        print_network(): Prints the names of all people and their friends.
    '''
    
    def __init__(self):
        """Create a SocialNetwork with an empty people dictionary.

        people maps person name (str) -> Person instance
        """
        self.people = {}

    def add_person(self, name):
        """Add a new person with the given name to the network.

        If the person already exists, print a helpful message and do nothing.
        """
        if name in self.people:
            print(f"Person '{name}' already exists!")
            return
        person = Person(name)
        self.people[name] = person

    def add_friendship(self, person1_name, person2_name):
        """Create a bidirectional friendship between two people by name.

        If either person is not in the network, print a helpful error.
        """
        missing = [n for n in (person1_name, person2_name) if n not in self.people]
        if missing:
            # If one missing, mimic example message: "Friendship not created. Johnny doesn't exist!"
            if len(missing) == 1:
                print(f"Friendship not created. {missing[0]} doesn't exist!")
            else:
                print(f"Friendship not created. {', '.join(missing)} don't exist!")
            return

        p1 = self.people[person1_name]
        p2 = self.people[person2_name]

        # Use Person.add_friend to handle duplicates/self-checks
        p1.add_friend(p2)
        p2.add_friend(p1)

    def print_network(self):
        """Print each person and a comma-separated list of their friends' names."""
        for name, person in self.people.items():
            friend_names = [f.name for f in person.friends]
            if friend_names:
                print(f"{name} is friends with: {', '.join(friend_names)}")
            else:
                print(f"{name} is friends with: ")



if __name__ == "__main__":
    # Build the network and run tests requested in the assignment
    network = SocialNetwork()

    # Add people (including attempting a duplicate)
    network.add_person("Alex")
    network.add_person("Jordan")
    network.add_person("Morgan")
    network.add_person("Taylor")
    network.add_person("Casey")
    network.add_person("Riley")
    network.add_person("Alex")  # duplicate test

    # Print the people dict (shows Person objects)
    print(network.people)

    # Create friendships
    network.add_friendship("Alex", "Jordan")
    network.add_friendship("Alex", "Morgan")
    network.add_friendship("Jordan", "Taylor")
    network.add_friendship("Jordan", "Johnny")  # Johnny doesn't exist
    network.add_friendship("Morgan", "Casey")
    network.add_friendship("Taylor", "Riley")
    network.add_friendship("Casey", "Riley")
    network.add_friendship("Morgan", "Riley")
    network.add_friendship("Alex", "Taylor")

    # Print the final network
    print()
    network.print_network()


    # Design memo (200-300 words)
    #
    # A social network is naturally modeled as a graph because individuals (nodes)
    # have pairwise relationships (edges) that are inherently non-hierarchical and
    # may form cycles. Graphs allow efficient representation of many-to-many
    # connections, which are common in social data: someone can be friends with
    # many people, and those people can be friends with each other. A simple list
    # or a tree would be insufficient: a list only captures an ordered collection
    # of items without relationship structure, and a tree imposes a strict
    # hierarchy (no cycles, one parent), which does not match the mutual and
    # symmetric nature of social relationships.
    #
    # Using an adjacency list (a dictionary mapping names to Person objects
    # containing lists of neighbor nodes) offers good average performance for
    # typical social-network operations. Adding a person is O(1). Creating a
    # friendship (edge) requires constant-time dictionary lookups and then
    # appending to lists — average O(1) per side — so O(1) overall. Printing the
    # entire network requires visiting every node and enumerating its neighbor
    # list; this is O(V + E) which is optimal for visiting all connections.
    #
    # Trade-offs: adjacency lists are memory-efficient for sparse graphs but less
    # efficient for test operations that require quick existence checks for an
    # edge (O(degree) unless auxiliary structures are used). Adjacency matrices
    # give O(1) edge-existence checks but cost O(N^2) memory, so they don't
    # scale well for large networks. In this small assignment, the adjacency
    # list balances simplicity, readability, and adequate performance.
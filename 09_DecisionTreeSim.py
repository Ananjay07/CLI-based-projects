import networkx as nx
import matplotlib.pyplot as plt

tree = nx.DiGraph()
root = "Start"
tree.add_node(root)
current_node = root

possible_numbers = list(range(10))

QUESTIONS = [
    ("Is the number even?", lambda n: n % 2 == 0),
    ("Is the number greater than 4?", lambda n: n > 4),
    ("Is the number divisible by 3?", lambda n: n % 3 == 0),
    ("Is the number less than 3?", lambda n: n < 3),
    ("Is the number less than 7?", lambda n: n < 7),
]

def select_best_question(possible_numbers):
    for question, rule in QUESTIONS:
        yes = [n for n in possible_numbers if rule(n)]
        no = [n for n in possible_numbers if not rule(n)]

        if yes and no:   # meaningful split
            return question, rule

    return None, None

def visualize_tree(tree, root):
    pos = hierarchical_layout(tree, root)
    edge_labels = nx.get_edge_attributes(tree, "decision")

    plt.figure(figsize=(14, 10))
    nx.draw(
        tree,
        pos,
        with_labels=True,
        node_size=3000,
        node_color="lightblue",
        font_size=9,
        font_weight="bold"
    )
    nx.draw_networkx_edge_labels(
        tree,
        pos,
        edge_labels=edge_labels,
        font_color="red"
    )
    plt.title("BINARY Decision Tree (YES / NO)")
    plt.axis("off")
    plt.show()


def hierarchical_layout(tree, root, width=1., vert_gap=0.2, vert_loc=0, xcenter=0.5):
    pos = {}

    def _dfs(node, x, y, dx):
        pos[node] = (x, y)
        children = list(tree.successors(node))
        if len(children) == 2:
            _dfs(children[0], x - dx, y - vert_gap, dx / 2)
            _dfs(children[1], x + dx, y - vert_gap, dx / 2)
        elif len(children) == 1:
            _dfs(children[0], x, y - vert_gap, dx / 2)

    _dfs(root, xcenter, vert_loc, width)
    return pos

q_index = 0
asked = set()
print("Think of a number:")

while True:
    # If only one number left, guess it
    if len(possible_numbers) == 1:
        guess_node = f"Guess: {possible_numbers[0]}"

        tree.add_node(guess_node)
        tree.add_edge(current_node, guess_node, decision="FINAL")

        print(f"\n🎉 Your number is {possible_numbers[0]}")
        break

    # Select next question
    question, rule = None, None
    for q, r in QUESTIONS:
        if q in asked:
            continue
        yes = [n for n in possible_numbers if r(n)]
        no = [n for n in possible_numbers if not r(n)]
        if yes and no:
            question, rule = q, r
            asked.add(q)
            break

    if question is None:
        break

    tree.add_node(question)
    tree.add_edge(current_node, question)

    # CREATE BOTH CHILDREN (THIS IS THE KEY)
    yes_node = f"{question} → YES"
    no_node  = f"{question} → NO"

    tree.add_node(yes_node)
    tree.add_node(no_node)

    tree.add_edge(question, yes_node, decision="YES")
    tree.add_edge(question, no_node, decision="NO")

    print(f"\n❓ {question} (yes/no)")
    ans = input("> ").strip().lower()

    while ans not in ("yes", "no"):
        ans = input("Please answer yes or no: ").strip().lower()


    # Filter numbers
    if ans == "yes":
        possible_numbers = [n for n in possible_numbers if rule(n)]
        current_node = yes_node
    else:
        possible_numbers = [n for n in possible_numbers if not rule(n)]
        current_node = no_node
    
visualize_tree(tree, root)
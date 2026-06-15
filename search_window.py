from database import search_transaction


def perform_search(tree, keyword):

    for item in tree.get_children():

        tree.delete(item)

    results = search_transaction(keyword)

    for row in results:

        tree.insert(
            "",
            "end",
            values=row
        )
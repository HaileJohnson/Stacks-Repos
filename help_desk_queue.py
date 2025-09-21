# Import the Node class you created in node.py
from node import Node

# Implement your Queue class here
class Queue:
    def __init__(self):
        self.front = None
        self.rear = None

    def enqueue(self, value):
        new_node = Node(value)
        if self.rear is None:
            self.front = self.rear = new_node
        else:
            self.rear.next = new_node
            self.rear = new_node

    def dequeue(self):
        if self.front is None:
            print("Queue is empty. No customers to help.")
            return None
        value = self.front.value
        self.front = self.front.next
        if self.front is None:
            self.rear = None
        return value

    def peek(self):
        if self.front is None:
            print("Queue is empty.")
            return None
        return self.front.value
    
    def print_queue(self):
        current = self.front
        if current is None:
            print(" Empty")
        else:
            while current:
                print(f"  {current.value}")
                current = current.next



def run_help_desk():
    help_desk_queue = Queue()
    

    while True:
        print("\n--- Help Desk Ticketing System ---")
        print("1. Add customer")
        print("2. Help next customer")
        print("3. View next customer")
        print("4. View all waiting customers")
        print("5. Exit")
        choice = input("Select an option: ")

        if choice == "1":
            name = input("Enter customer name: ")
            help_desk_queue.enqueue(name)
            
            print(f"{name} added to the queue.")

        elif choice == "2":
            served = help_desk_queue.dequeue()
            if served:
                print(f"{served} has been helped. ")


        elif choice == "3":
            next_customer = help_desk_queue,peek()
            if next_customer:
                print(f"Next customer to be helped: {next_customer}")


        elif choice == "4":
            print("\nWaiting customers:")
            help_desk_queue.print_queue()
            

        elif choice == "5":
            print("Exiting Help Desk System.")
            break
        else:
            print("Invalid option.")

if __name__ == "__main__":
    run_help_desk()

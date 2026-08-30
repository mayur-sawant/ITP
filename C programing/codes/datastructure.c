#include <stdio.h>
#include <stdlib.h>

// Node structure
struct Node {
    int data;
    struct Node* next;
};

struct Node* head = NULL;

// Create / Insert at end
void create(int value) {
    struct Node* newNode = (struct Node*)malloc(sizeof(struct Node));
    newNode->data = value;
    newNode->next = NULL;

    if (head == NULL) {
    	printf("my node is the first node\n");
        head = newNode;
    } else {
    	printf("my node is not first node");
        struct Node* temp = head;
        while (temp->next != NULL) {
            temp = temp->next;
        }
        temp->next = newNode;
    }
}

// Display list
void display() {
    struct Node* temp = head;
    if (temp == NULL) {
        printf("List is empty\n");
        return;
    }

    printf("Linked List: ");
    while (temp != NULL) {
        printf("%d -> ", temp->data);//10 20
        temp = temp->next;
    }
    printf("NULL\n");
}

// Count length
int count() {
    int cnt = 0;
    struct Node* temp = head;

    while (temp != NULL) {
        cnt++;//1
        temp = temp->next;
    }
    return cnt;
}

// Delete node by value
void delete(int value) {
    struct Node *temp = head, *prev = NULL;

    if (temp != NULL && temp->data == value) {
        head = temp->next;
        free(temp);
        printf("Deleted %d\n", value);
        return;
    }

    while (temp != NULL && temp->data != value) {
        prev = temp;
        temp = temp->next;
    }

    if (temp == NULL) {
        printf("Value not found\n");
        return;
    }

    prev->next = temp->next;
    free(temp);
    printf("Deleted %d\n", value);
}

// Main function
int main() {
    create(10);
     create(20);
     create(30);
     display();
     printf("Length of list: %d\n", count());
     delete(20);
	 display();
	    

    return 0;
}

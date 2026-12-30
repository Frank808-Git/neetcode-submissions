/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     ListNode *next;
 *     ListNode() : val(0), next(nullptr) {}
 *     ListNode(int x) : val(x), next(nullptr) {}
 *     ListNode(int x, ListNode *next) : val(x), next(next) {}
 * };
 */

class Solution {
public:
    bool hasCycle(ListNode* head) {
        if (!head)
            return false;

        ListNode* tracker = head;
        ListNode* fast = head->next;
        bool move = false;

        for (; fast; fast = fast->next)
        {

            if (tracker == fast)
                return true;
            
            if (move)
            {
                move = false;
                tracker = tracker->next;
            }
            else
            {
                move = true;
            }
        }
        return false;
    }
};

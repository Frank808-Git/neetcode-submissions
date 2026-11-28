class Solution {
public:
    vector<vector<int>> threeSum(vector<int>& nums) {
        //Target sum is 0

        int len = nums.size() - 1;
        int start = 0;
        int end = len;

        sort(nums.begin(), nums.end());

        int sum = 0;

        vector<int> triple;
        vector<vector<int>> result;

        //[-4, -1, -1, 0, 1, 2]

        for (int i = 0; i <= len; ++i)
        {
            if (i > 0 && nums[i] == nums[i - 1])
                continue;
                
            triple.clear();
            start = i + 1;
            end = len;

            int target = -nums[i];

            while(start < end)
            {
                sum = nums[start] + nums[end];
                if (sum < target)
                    ++start;
                else if (sum > target)
                    --end;
                else
                {
                    triple = {nums[i], nums[start], nums[end]};
                    result.push_back(triple);
                    int prev = nums[start];
                    while (prev == nums[start] && start < end)
                        ++start;
                }
            }
        }
        return result;
    }
};

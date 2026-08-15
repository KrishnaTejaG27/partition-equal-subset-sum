from solution import Solution


def test_example1():
    nums = [1, 5, 11, 5]
    assert Solution().canPartition(nums) is True


def test_example2():
    nums = [1, 2, 3, 5]
    assert Solution().canPartition(nums) is False


def test_single_element():
    nums = [2]
    assert Solution().canPartition(nums) is False


def test_equal_pair():
    nums = [2, 2]
    assert Solution().canPartition(nums) is True


def test_larger_case():
    nums = [3, 3, 3, 4, 5]
    assert Solution().canPartition(nums) is True


if __name__ == "__main__":
    test_example1()
    test_example2()
    test_single_element()
    test_equal_pair()
    test_larger_case()

    print("All tests passed!")

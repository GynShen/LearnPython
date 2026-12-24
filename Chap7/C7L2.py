# Assignment
# Complete compare_heights. Use == to answer these questions and store each result in a separate boolean variable:
    # Are Mustang and Edward the same height?
    # Are Alphonse and Edward the same height?
    # Are Winry and Alphonse the same height?
# Return the three booleans in the order listed above.

def compare_heights(edward_height, alphonse_height, winry_height, mustang_height):
    ## Method 1:
    # return mustang_height == edward_height, alphonse_height == edward_height, winry_height == alphonse_height

    ## Method 2:
    # is_mustang_same_as_edward = False
    # is_alphonse_same_as_edward = False
    # is_winry_same_as_alphonse = False
    # if mustang_height == edward_height:
    #     is_mustang_same_as_edward = True
    # if alphonse_height == edward_height:
    #     is_alphonse_same_as_edward = True
    # if winry_height == alphonse_height:
    #     is_winry_same_as_alphonse = True
    # return is_mustang_same_as_edward, is_alphonse_same_as_edward, is_winry_same_as_alphonse

    ## Method 3:
    is_mustang_same_as_edward = mustang_height == edward_height
    is_alphonse_same_as_edward = alphonse_height == edward_height
    is_winry_same_as_alphonse = winry_height == alphonse_height
    return is_mustang_same_as_edward, is_alphonse_same_as_edward, is_winry_same_as_alphonse
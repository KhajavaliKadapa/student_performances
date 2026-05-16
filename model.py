import java.util.*;

public class OptimalPageReplacement {

    public static int optimalPageReplacement(int[] pages, int capacity) {

        int pageFaults = 0;
        ArrayList<Integer> memory = new ArrayList<>();

        for (int i = 0; i < pages.length; i++) {

            int page = pages[i];

            // If page not in memory → Page Fault
            if (!memory.contains(page)) {

                // If space available → add directly
                if (memory.size() < capacity) {
                    memory.add(page);
                } else {
                    // Replace optimal page
                    int index = findFarthestPage(i, memory, pages);
                    memory.set(index, page);
                }

                pageFaults++;
            }
        }

        return pageFaults;
    }

    public static int findFarthestPage(int currentIndex, ArrayList<Integer> memory, int[] pages) {

        int farthestIndex = -1;
        int farthestDistance = -1;

        for (int i = 0; i < memory.size(); i++) {

            int page = memory.get(i);
            int distance = -1;

            // Check future use
            for (int j = currentIndex + 1; j < pages.length; j++) {
                if (page == pages[j]) {
                    distance = j;
                    break;
                }
            }

            // If page not used again → best to replace
            if (distance == -1) {
                return i;
            }

            // Find farthest used page
            if (distance > farthestDistance) {
                farthestDistance = distance;
                farthestIndex = i;
            }
        }

        return farthestIndex;
    }

    public static void main(String[] args) {

        int[] pages = {2, 3, 2, 1, 5, 2, 4, 5, 3, 2, 5, 2};
        int capacity = 3;

        int faults = optimalPageReplacement(pages, capacity);

        System.out.println("Total Page Faults: " + faults);
    }
}
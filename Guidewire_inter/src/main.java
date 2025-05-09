import jdk.jfr.Frequency;

import java.util.*;
public class main {
    public static void main(String[] args){

        Map<Character, Integer> frequencyMap = new HashMap<>();

        String rot = "   Trululu Tralala Cocodrilio Bombardino";

        rot  = rot.toLowerCase();
        rot = rot.strip();

        for (char c : rot.toCharArray()) {
            if (frequencyMap.containsKey(c)){
                frequencyMap.put(c, frequencyMap.get(c) + 1);
            }
            else {
                frequencyMap.put(c, 1);
            }
        }
        /*
        List<List<Integer>> data = Arrays.asList(
                Arrays.asList(1, 2),
                Arrays.asList(9),
                Arrays.asList(3, 4, 5)
        );

        List<Integer> single = List.of(1, 2, 3, 4, 5);

        DiegoIterator diego = new DiegoIterator(data);

        while(diego.hasNext()) {
            System.out.println(diego.next() + " ");
        }

        List<String> poopies = List.of("Alice", "Diego", "Damian");
        poopie wow = new poopie(poopies);

       while(wow.hasNext()) {
           System.out.println(wow.next());
       }

       whoops whoops = new whoops(single);

       while (whoops.hasNext()) {
           System.out.println(whoops.next());
       }

        String name = "Diego Damian";
        String reversed = "";

       for(int i = name.length()- 1; i >= 0; i--){
           reversed += name.charAt(i);
       }

        System.out.println(reversed);

       StringBuilder sb = new StringBuilder(name);
       sb.reverse();

        System.out.println(sb);
         */

    }
}

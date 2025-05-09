import  java.util.*;
public class poopie implements Iterator <String>{

    private List<String> list;
    private int idx = 0;

    public poopie(List<String> list) {
        this.list = list;
    }

    @Override
    public boolean hasNext(){

        return idx < list.size();
    }
    @Override
    public String next() {
        if (!hasNext())
            throw new NoSuchElementException();
        return list.get(idx++);
    }
}

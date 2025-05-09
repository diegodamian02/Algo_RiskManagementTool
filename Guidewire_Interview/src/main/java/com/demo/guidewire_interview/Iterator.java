package com.demo.guidewire_interview;
import java.util.*;
public class Iterator implements Iterator<Integer>{
    private List <List<Integer>> nestedList;
    private int outerIndex;
    private int innerIndex;

    public Iterator(List<List<Integer>> nestedList) {
        this.nestedList = nestedList;
        this.outerIndex = 0;
        this.innerIndex = 0;
    }
}

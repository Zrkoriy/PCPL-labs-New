let pair (a, b) = (a + b, a * b)
let pair2 a b = (a + b, a * b)
printfn "1. %A %A" (pair (2, 3)) (pair2 2 3)

let rec sum a b =
    if a > b then 0 else a + sum (a + 1) b

let rec sum2 a b s =
    if a > b then s else sum2 (a + 1) b (s + a)

printfn "2. %d" (sum 1 10)
printfn "3. %d" (sum2 1 10 0)

let rec red n =
    if n > 0 then
        printfn "Red"
        green (n - 1)
and green n =
    if n > 0 then
        printfn "Green"
        yellow (n - 1)
and yellow n =
    if n > 0 then
        printfn "Yellow"
        red (n - 1)

printfn "4."
red 6

let calc (a: int, b: int, c: int, f) = f a b c
let calc2 (a: int) (b: int) (c: int) f = f a b c
printfn "5. %d %d" (calc (1, 2, 3, fun a b c -> a+b+c)) (calc2 1 2 3 (fun a b c -> a+b+c))

let tuple a b c = (a,b,c)
let tuple2 a b c = (a+1,b+1.0,c+"!")
printfn "6. %A %A" (tuple 1 "abc" true) (tuple2 1 2.5 "abc")

let inline add a b c = a+b+c
let addInt a b c = add (a:int) b c
let addFloat a b c = add (a:float) b c
let addString a b c = add (a:string) b c
printfn "7. %d %g %s" (addInt 1 2 3) (addFloat 1.5 2.0 3.0) (addString "a" "b" "c")

let nums = [1..10]
let triples = [for x in nums do if x % 2 = 0 then yield (x,x*x,x*x*x)]
printfn "8. %A" triples

let rec squares (xs: int list) =
    if List.isEmpty xs then [] else xs.Head * xs.Head :: squares xs.Tail

let rec squares2 = function
    | [] -> []
    | (xs: int list) -> xs.Head * xs.Head :: squares2 xs.Tail

printfn "9. %A %A" (squares nums) (squares2 nums)

let twice x = x*2
let even x = x%2=0
let data = [5;2;3;4;1]
let prep xs = List.sort (List.map twice (List.filter even xs))
printfn "10. %d %d %A" (List.sum (prep data)) (List.fold (+) 0 (prep data)) (List.zip (prep data) [1;2])

let p1 = data |> List.filter even |> List.map twice |> List.sort |> List.sum
let p2 = data |> List.filter even |> List.map twice |> List.sort |> List.fold (+) 0
let p3 = data |> List.filter even |> List.map twice |> List.sort |> fun xs -> List.zip xs [1;2]
printfn "11. %d %d %A" p1 p2 p3

let c1 = List.filter even >> List.map twice >> List.sort >> List.sum
let c2 = List.filter even >> List.map twice >> List.sort >> List.fold (+) 0
let c3 = List.filter even >> List.map twice >> List.sort >> fun xs -> List.zip xs [1;2]
printfn "12. %d %d %A" (c1 data) (c2 data) (c3 data)

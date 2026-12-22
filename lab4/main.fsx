// 1. Кортеж параметров и каррированная функция.
let divideTuple (dividend, divisor) = dividend / divisor, dividend % divisor
let divideCurried dividend divisor = dividend / divisor, dividend % divisor

// 2–3. Обычная рекурсия и хвостовая рекурсия.
let rec rangeSum first last =
    if first > last then 0
    else first + rangeSum (first + 1) last

let rangeSumTail first last =
    let rec loop current total =
        if current > last then total
        else loop (current + 1) (total + current)
    loop first 0

// 4. Остаток от деления числа, записанного двоичной строкой, на три.
// При чтении бита b новый остаток равен (2 * остаток + b) % 3.
let divisibleByThree bits =
    let rec stateZero = function
        | [] -> true
        | 0 :: rest -> stateZero rest
        | 1 :: rest -> stateOne rest
        | _ -> invalidArg "bits" "Допустимы только 0 и 1"
    and stateOne = function
        | [] -> false
        | 0 :: rest -> stateTwo rest
        | 1 :: rest -> stateZero rest
        | _ -> invalidArg "bits" "Допустимы только 0 и 1"
    and stateTwo = function
        | [] -> false
        | 0 :: rest -> stateOne rest
        | 1 :: rest -> stateTwo rest
        | _ -> invalidArg "bits" "Допустимы только 0 и 1"
    stateZero bits

// 5–7. Функции высшего порядка, вывод типов и обобщённая частичная настройка.
let combine x y z operation = operation x y z
let genericTriple first second third = (first, second, third)
let inferredTriple number fraction text = (number + 1, fraction / 2.0, text + "!")

let makeAdder add first =
    fun second -> add first second

let addInt = makeAdder (+) 2
let addFloat = makeAdder (+) 1.5
let addString = makeAdder (+) "ИУ"

// 8–9. List comprehension и обход списков через Head и Tail.
let evenPowers = [for n in 1 .. 10 do if n % 2 = 0 then yield (n, n * n, n * n * n)]

let rec squaresIf (values: int list) =
    if values.IsEmpty then []
    else values.Head * values.Head :: squaresIf values.Tail

let rec squaresMatch (values: int list) =
    match values with
    | [] -> []
    | _ -> values.Head * values.Head :: squaresMatch values.Tail

// 10–12. Одинаковые преобразования в трёх формах записи.
let doubleValues = List.map (fun n -> n * 2)
let keepMultiplesOfFour = List.filter (fun n -> n % 4 = 0)
let foldSum = List.fold (+) 0

let pairWithRanks values =
    List.zip [1 .. List.length values] values

let sortedFiltered values =
    List.sort (keepMultiplesOfFour (doubleValues values))

let nested values =
    (List.sum (sortedFiltered values),
     foldSum (sortedFiltered values),
     pairWithRanks (sortedFiltered values))

let piped values =
    let prepared = values |> doubleValues |> keepMultiplesOfFour |> List.sort
    (prepared |> List.sum, prepared |> foldSum, prepared |> pairWithRanks)

let composed values =
    let prepare = doubleValues >> keepMultiplesOfFour >> List.sort
    ((prepare >> List.sum) values,
     (prepare >> foldSum) values,
     (prepare >> pairWithRanks) values)

let sample = [9; 2; 6; 3; 4]
printfn "1. Кортеж %A и каррирование %A" (divideTuple (17, 5)) (divideCurried 17 5)
printfn "2–3. Рекурсия %d и хвостовая рекурсия %d" (rangeSum 1 14) (rangeSumTail 1 14)
printfn "4. Автомат для 110 и 101: %b, %b" (divisibleByThree [1; 1; 0]) (divisibleByThree [1; 0; 1])
printfn "5. Лямбда для 1, 2, 3: %d" (combine 1 2 3 (fun x y z -> x + y + z))
printfn "6. Тройки %A и %A" (genericTriple true 14 "A") (inferredTriple 14 3.0 "A")
printfn "7. Сложения %d, %.1f, %s" (addInt 3) (addFloat 2.0) (addString "5")
printfn "8. Чётные числа, квадраты и кубы %A" evenPowers
printfn "9. Квадраты с if %A и match %A" (squaresIf sample) (squaresMatch sample)
printfn "10. Вложенные вызовы %A" (nested sample)
printfn "11. Конвейер %A" (piped sample)
printfn "12. Композиция %A" (composed sample)

let expected = (24, 24, [(1, 4); (2, 8); (3, 12)])
let checks =
    [ divideTuple (17, 5) = (3, 2) && divideCurried 17 5 = (3, 2)
      rangeSum 1 14 = 105 && rangeSumTail 1 14 = 105 && rangeSumTail 4 1 = 0
      [0..31] |> List.forall (fun n ->
          let bits = [for shift in 4 .. -1 .. 0 -> (n >>> shift) &&& 1]
          divisibleByThree bits = (n % 3 = 0))
      combine 1 2 3 (fun x y z -> x + y + z) = 6
      genericTriple true 14 "A" = (true, 14, "A") && inferredTriple 14 3.0 "A" = (15, 1.5, "A!")
      addInt 3 = 5 && addFloat 2.0 = 3.5 && addString "5" = "ИУ5"
      evenPowers = [(2, 4, 8); (4, 16, 64); (6, 36, 216); (8, 64, 512); (10, 100, 1000)]
      squaresIf sample = [81; 4; 36; 9; 16] && squaresMatch sample = squaresIf sample
      nested sample = expected && piped sample = expected && composed sample = expected
      nested [] = (0, 0, []) && piped [] = nested [] && composed [] = nested [] ]

if not (List.forall id checks) then failwithf "Ошибка проверки: %A" checks
printfn "Все проверки пройдены (%d групп)" checks.Length

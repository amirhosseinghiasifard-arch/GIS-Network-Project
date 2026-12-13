
<?php

if (isset($_GET['x1'], $_GET['y1'], $_GET['x2'], $_GET['y2'])) {

    $x1 = (float) $_GET['x1'];
    $y1 = (float) $_GET['y1'];
    $x2 = (float) $_GET['x2'];
    $y2 = (float) $_GET['y2'];

    $distance = sqrt(pow($x2 - $x1, 2) + pow($y2 - $y1, 2));

    echo "Point 1: ($x1, $y1)<br>";
    echo "Point 2: ($x2, $y2)<br>";
    echo "Distance: $distance";
    
} else {
    echo "Please enter the coordinates in the URL.";
}

?>

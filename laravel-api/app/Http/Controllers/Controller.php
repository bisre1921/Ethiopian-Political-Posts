<?php

namespace App\Http\Controllers;

use OpenApi\Attributes as OA;

#[OA\Info(
    version: "1.0.0",
    title: "Ethiopian Political Posts API",
    description: "REST API for Ethiopian political and election-related posts with bilingual (Amharic/English) classification"
)]
#[OA\Server(url: "http://localhost:8000", description: "Local Development Server")]
#[OA\Tag(name: "Posts", description: "Operations for political posts")]
#[OA\Tag(name: "Health", description: "API health check")]
abstract class Controller
{
    //
}

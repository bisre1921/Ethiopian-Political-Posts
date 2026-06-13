<?php

use App\Http\Controllers\PostController;
use Illuminate\Support\Facades\Route;

Route::get('/posts', [PostController::class, 'index']);

Route::get('/health', function () {
    return response()->json([
        'status' => 'ok',
        'message' => 'Ethiopian Posts API is running'
    ]);
});

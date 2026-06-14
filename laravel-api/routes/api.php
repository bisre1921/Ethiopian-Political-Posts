<?php

use App\Http\Controllers\PostController;
use Illuminate\Support\Facades\Route;

// Get all posts or filter by classification
Route::get('/posts', [PostController::class, 'index']);

// Get statistics
Route::get('/posts/stats', [PostController::class, 'stats']);

// Get single post by ID
Route::get('/posts/{id}', [PostController::class, 'show']);

// Health check endpoint
Route::get('/health', [PostController::class, 'health']);

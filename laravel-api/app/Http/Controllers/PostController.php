<?php

namespace App\Http\Controllers;

use App\Models\Post;
use Illuminate\Http\Request;
use OpenApi\Attributes as OA;

class PostController extends Controller
{
    #[OA\Get(
        path: '/api/posts',
        summary: 'Get all posts or filter by classification',
        tags: ['Posts'],
        parameters: [
            new OA\Parameter(
                name: 'classification',
                in: 'query',
                required: false,
                schema: new OA\Schema(type: 'string', enum: ['information', 'incident'])
            )
        ],
        responses: [
            new OA\Response(
                response: 200,
                description: 'Successful operation',
                content: new OA\JsonContent(
                    properties: [
                        new OA\Property(property: 'success', type: 'boolean'),
                        new OA\Property(property: 'count', type: 'integer'),
                        new OA\Property(
                            property: 'data',
                            type: 'array',
                            items: new OA\Items(
                                properties: [
                                    new OA\Property(property: 'id', type: 'integer'),
                                    new OA\Property(property: 'source_url', type: 'string'),
                                    new OA\Property(property: 'content', type: 'string'),
                                    new OA\Property(property: 'media_url', type: 'string'),
                                    new OA\Property(property: 'page_name', type: 'string'),
                                    new OA\Property(property: 'post_date', type: 'string', format: 'date-time'),
                                    new OA\Property(property: 'classification', type: 'string', enum: ['information', 'incident'])
                                ]
                            )
                        )
                    ]
                )
            )
        ]
    )]
    public function index(Request $request)
    {
        try {
            $classification = $request->get('classification');
            
            $query = Post::orderBy('post_date', 'desc');
            
            if ($classification && in_array($classification, ['information', 'incident'])) {
                $query->where('classification', $classification);
            }
            
            $posts = $query->get();
            
            return response()->json([
                'success' => true,
                'count' => $posts->count(),
                'data' => $posts
            ]);
            
        } catch (\Exception $e) {
            return response()->json([
                'success' => false,
                'message' => 'Error fetching posts'
            ], 500);
        }
    }
}
